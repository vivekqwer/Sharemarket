"""Worker supervisor: starts with the PC (Windows logon task) and keeps every data/research job running.

Design
- A pool of "helpers" (threads) runs scheduled jobs; HELPERS caps how many run at once (default 6, env HELPERS).
  Heavy jobs (CPU/network hungry) are additionally limited by HEAVY_SLOTS (default 2): this PC is an i3 with 8 GB,
  and more parallel network jobs from one IP only get it rate-limited (YouTube already blocks this IP).
- Long-running scripts (YouTube captions, video frames, web dashboard) are kept alive as child processes.
- Status of every job is written to data/workers/status.json (shown on the dashboard Admin page).
- Single instance (data/workers/supervisor.pid). Stop with:  python -m workers.supervisor --stop
Railway later: run `python -m workers.supervisor` as a separate worker service (see ROADMAP.md).
"""
import json
import os
import subprocess
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
for p in (ROOT, ROOT / "data_pipeline", ROOT / "learning"):
    sys.path.insert(0, str(p))

import psutil  # noqa: E402


def _no_throttle(pid: int | None = None) -> None:
    """Tell Windows NOT to power-throttle (EcoQoS-suspend) this process. Hidden below-normal background
    processes were being fully suspended by power management, freezing the supervisor/workers. Best-effort."""
    if os.name != "nt":
        return
    try:
        import ctypes
        from ctypes import wintypes
        PROC_POWER_THROTTLING = 4
        EXECUTION_SPEED = 0x1

        class STATE(ctypes.Structure):
            _fields_ = [("Version", wintypes.ULONG), ("ControlMask", wintypes.ULONG), ("StateMask", wintypes.ULONG)]
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        if pid is None:
            h = k.GetCurrentProcess()
            close = False
        else:
            h = k.OpenProcess(0x0200, False, pid)   # PROCESS_SET_INFORMATION
            close = True
        if not h:
            return
        st = STATE(1, EXECUTION_SPEED, 0)            # ControlMask set + StateMask 0 = throttling OFF
        k.SetProcessInformation(h, PROC_POWER_THROTTLING, ctypes.byref(st), ctypes.sizeof(st))
        if close:
            k.CloseHandle(h)
    except Exception:
        pass


WDIR = ROOT / "data" / "workers"
WDIR.mkdir(parents=True, exist_ok=True)
LOGS = ROOT / "logs"
LOGS.mkdir(exist_ok=True)
STATUS = WDIR / "status.json"
PIDFILE = WDIR / "supervisor.pid"
PY = str(ROOT / ".venv" / "Scripts" / "python.exe") if (ROOT / ".venv" / "Scripts" / "python.exe").exists() else sys.executable

HELPERS = int(os.getenv("HELPERS", "6"))
HEAVY_SLOTS = int(os.getenv("HEAVY_SLOTS", "2"))
NEWS_HELPERS = int(os.getenv("NEWS_HELPERS", "8"))     # threads inside the research batch (I/O bound)

HEAVY = threading.Semaphore(HEAVY_SLOTS)
_lock = threading.Lock()
state: dict[str, dict] = {}


def log(msg: str) -> None:
    line = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    with open(LOGS / "workers.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def save_status() -> None:
    with _lock:
        tmp = STATUS.with_suffix(".tmp")
        tmp.write_text(json.dumps({"updated": datetime.now(timezone.utc).isoformat(), "pid": os.getpid(), "helpers": HELPERS,
                                   "heavy_slots": HEAVY_SLOTS, "jobs": state}, default=str), encoding="utf-8")
        tmp.replace(STATUS)


# ---------------------------------------------------------------- job bodies (python callables)
def job_news_feed():
    import news
    return f"{news.collect()} new articles"


def job_prices_daily():
    import prices
    prices.run_daily(period="1mo")
    return "daily prices refreshed"


def job_prices_intraday():
    import prices
    prices.run_intraday()
    return "intraday (1m/5m/1h) collected"


def job_signals():
    import signals
    signals.run()
    return "signals rebuilt"


def job_research():
    from research import batch
    s = batch.run(top_n=int(os.getenv("RESEARCH_TOP_N", "60")), helpers=NEWS_HELPERS, log=log)
    return f"{s['counts']} ledger+{s['new_ledger_entries']}"


def job_ledger():
    from research import ledger
    return str(ledger.resolve_open())


def job_auto_learn():
    """Claude API video understanding (Batch API, hard budget cap in data/knowledge/api_state.json)."""
    r = subprocess.run([PY, "-W", "ignore", str(ROOT / "learning" / "auto_learn.py")], capture_output=True, text=True,
                       timeout=3600, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    lines = [l for l in (r.stdout or "").splitlines() if l.strip()]
    return lines[-1][:250] if lines else f"exit {r.returncode}"


def job_backtests():
    """Weekly: refresh backtests so newly learned strategies are enabled/disabled by evidence."""
    codes = []
    for script in ("run_backtests.py", "gate_backtest.py"):
        r = subprocess.run([PY, "-W", "ignore", str(ROOT / "learning" / script)], capture_output=True, text=True,
                           timeout=4 * 3600, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        codes.append(r.returncode)
    return f"exit codes {codes}"


# name, interval seconds, function, heavy?, first-run delay seconds
JOBS = [
    ("news_feed", 20 * 60, job_news_feed, False, 5),
    ("ledger_resolve", 60 * 60, job_ledger, False, 30),
    ("auto_learn", 30 * 60, job_auto_learn, False, 120),
    ("prices_daily", 12 * 3600, job_prices_daily, True, 60),
    ("signals", 12 * 3600, job_signals, True, 3 * 3600 // 4),          # after prices_daily
    ("research_batch", 6 * 3600, job_research, True, 90 * 60),
    ("prices_intraday", 24 * 3600, job_prices_intraday, True, 120),
    ("backtests", 7 * 24 * 3600, job_backtests, True, 6 * 3600),
]

# long-running child processes kept alive: name, argv, log file, process marker, re-check hours after a clean finish
NORMAL_PRIORITY = {"shorts_audio"}
FRAME_HELPERS = int(os.getenv("FRAME_HELPERS", "2"))        # user: 2 workers, slow but reliable (2026-11-30)
FRAME_PAUSE = os.getenv("FRAME_PAUSE", "15")                 # seconds between videos (gentler on a slow link)
VIDEOS_PER_DAY = os.getenv("VIDEOS_PER_DAY", "100")     # ~1.5 MB per Short -> ~150 MB/day (internet is mobile data)
SERVICES = [
    ("web_dashboard", [PY, "-m", "uvicorn", "app.main:app", "--app-dir", str(ROOT / "backend"), "--host", "127.0.0.1",
                       "--port", os.getenv("PORT", "8000")], "web.log", str(ROOT / "backend"), 0.05),
    ("youtube_captions", [PY, str(ROOT / "data_pipeline" / "youtube.py")], "youtube_worker.log",
     str(ROOT / "data_pipeline" / "youtube.py"), 6),
    # Shorts only, capped per day. Tier 2/3 = long videos (GBs of downloads), run manually when on unlimited internet:
    #   python learning/video_pipeline.py --priority --tier 2 --no-audio
    # ALL Shorts (strategy-titled first), no daily cap (user: learn every video first, 2026-11-29). ~1.5 MB per Short.
    # FRAME_HELPERS parallel download helpers, each on its own slice (more = YouTube 429 + CPU overload on this PC).
    *[(f"video_frames_{k}", [PY, "-W", "ignore", str(ROOT / "learning" / "video_pipeline.py"), "--shorts-only",
                              "--no-audio", "--shard", f"{k}/{FRAME_HELPERS}", "--pause", FRAME_PAUSE],
       f"video_worker_{k}.log",
       f"video_pipeline.py --shorts-only --no-audio --shard {k}/{FRAME_HELPERS}", 6) for k in range(FRAME_HELPERS)],
    # one long video at a time (user: "ek badi wali video"): strategy videos 3-20 min first, frame every 10 s at 480p.
    # ~20-60 MB per video on mobile data. Audio for long videos still comes from captions only.
    # long-video downloads are huge (20-60 MB) and fail on the current slow/blocked link; paused so the 2 Shorts
    # workers get the full bandwidth. Re-enable later with RUN_LONG=1 once the connection/cookies are sorted.
    *([("video_long", [PY, "-W", "ignore", str(ROOT / "learning" / "video_pipeline.py"), "--priority", "--tier", "2",
                       "--no-audio", "--pause", "30"], "video_long.log",
       "video_pipeline.py --priority --tier 2 --no-audio", 6)] if os.getenv("RUN_LONG") == "1" else []),
    # local Whisper for priority Shorts whose captions are blocked (tiny audio downloads)
    ("shorts_audio", [PY, "-W", "ignore", str(ROOT / "learning" / "audio_shorts.py")], "audio_worker.log",
     str(ROOT / "learning" / "audio_shorts.py"), 6),
]


def python_cmdlines() -> list[tuple[int, str]]:
    """(pid, lowercase cmdline) of Python processes only. Reading every process's cmdline is slow on Windows,
    so filter by name first (cheap) and read cmdline only for python ones."""
    out = []
    for p in psutil.process_iter(["name", "pid"]):
        try:
            if "python" not in (p.info["name"] or "").lower() or p.pid == os.getpid():
                continue
            out.append((p.pid, " ".join(p.cmdline()).replace("/", "\\").lower()))
        except Exception:
            continue
    return out


def already_running(marker: str, procs: list[tuple[int, str]]) -> int | None:
    marker = marker.replace("/", "\\").lower()
    for pid, cl in procs:
        if marker in cl:
            return pid
    return None


def run_job(name, fn, heavy):
    s = state[name]
    if s.get("running"):
        return
    s["running"] = True
    s["started"] = datetime.now(timezone.utc).isoformat()
    save_status()
    sem = HEAVY if heavy else None
    try:
        if sem:
            sem.acquire()
        log(f"START {name}")
        t0 = time.time()
        msg = fn()
        s.update(ok=True, message=str(msg)[:300], seconds=round(time.time() - t0))
        log(f"OK    {name} {s['seconds']}s {s['message']}")
    except Exception as e:
        s.update(ok=False, message=repr(e)[:300])
        log(f"FAIL  {name}: {traceback.format_exc()[-600:]}")
    finally:
        if sem:
            sem.release()
        s["running"] = False
        s["last_run"] = datetime.now(timezone.utc).isoformat()
        s["next_due"] = time.time() + s["interval"]
        save_status()


def ensure_services(children: dict) -> None:
    procs = python_cmdlines()
    for name, argv, logname, marker, recheck_h in SERVICES:
        s = state.setdefault(name, {"kind": "service"})
        ch = children.get(name)
        if ch is not None and ch.poll() is None:
            s.update(running=True, pid=ch.pid)
            continue
        ext = already_running(marker, procs)
        if ext is not None:
            s.update(running=True, pid=ext, message="running")
            continue
        if name == "web_dashboard" and os.getenv("NO_WEB") == "1":
            continue
        if ch is not None and ch.poll() == 0 and "finished_at" not in s:
            s["finished_at"] = time.time()
            s["backoff_until"] = time.time() + recheck_h * 3600     # finished (or daily cap reached)
            s["message"] = f"finished this round; next run in {recheck_h} h"
            children.pop(name, None)
            ch = None
            continue
        if time.time() < s.get("backoff_until", 0):
            continue
        s.pop("finished_at", None)
        if ch is not None:
            s["restarts"] = s.get("restarts", 0) + 1
            s["backoff_until"] = time.time() + 120          # crash: no restart loop faster than every 2 min
        out = open(LOGS / logname, "a", encoding="utf-8")
        # below-normal CPU priority: the user's other projects on this PC keep precedence
        # (user choice 2026-11-29: local Whisper runs at normal priority, everything else below normal)
        prio = 0 if name in NORMAL_PRIORITY else subprocess.BELOW_NORMAL_PRIORITY_CLASS
        flags = (subprocess.CREATE_NO_WINDOW | prio) if os.name == "nt" else 0
        children[name] = subprocess.Popen(argv, cwd=str(ROOT), stdout=out, stderr=subprocess.STDOUT, creationflags=flags,
                                          env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        s.update(running=True, pid=children[name].pid, started=datetime.now(timezone.utc).isoformat())
        _no_throttle(children[name].pid)            # keep Windows from power-suspending this worker
        log(f"SERVICE started {name} pid={children[name].pid}")
    save_status()


def single_instance() -> bool:
    if PIDFILE.exists():
        try:
            pid = int(PIDFILE.read_text())
            p = psutil.Process(pid)
            if p.is_running() and "supervisor" in " ".join(p.cmdline()).lower():
                return False
        except Exception:
            pass
    PIDFILE.write_text(str(os.getpid()))
    return True


def main():
    if "--stop" in sys.argv:
        if PIDFILE.exists():
            try:
                psutil.Process(int(PIDFILE.read_text())).terminate()
                print("supervisor stopped (child services keep running; stop them from Task Manager if needed)")
            except Exception as e:
                print("not running:", e)
        return
    if not single_instance():
        print("supervisor already running")
        return
    try:   # scheduled jobs (prices, research...) also run at below-normal priority
        psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if os.name == "nt" else 10)
    except Exception:
        pass
    _no_throttle()                                  # stop Windows power-suspending the supervisor itself
    log(f"supervisor up pid={os.getpid()} helpers={HELPERS} heavy={HEAVY_SLOTS}")
    now = time.time()
    for name, interval, fn, heavy, delay in JOBS:
        state[name] = {"kind": "job", "interval": interval, "heavy": heavy, "running": False, "next_due": now + delay}
    children: dict = {}
    pool = ThreadPoolExecutor(max_workers=HELPERS)
    try:
        while True:
            try:
                ensure_services(children)
                t = time.time()
                for name, interval, fn, heavy, delay in JOBS:
                    s = state[name]
                    if not s["running"] and t >= s["next_due"]:
                        pool.submit(run_job, name, fn, heavy)
                        s["next_due"] = t + 10**9        # reset by run_job when finished
                save_status()
            except Exception:
                log("LOOP ERROR " + traceback.format_exc()[-500:])
            time.sleep(30)
    except KeyboardInterrupt:
        pass
    finally:
        PIDFILE.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
