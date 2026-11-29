"""List every video on the configured YouTube channels and fetch their transcripts.

Output: data/youtube/<channel>/videos.json and data/youtube/<channel>/transcripts/<id>.json
Resumable: already-fetched transcripts are skipped. Videos without captions are recorded.
"""
import json
import random
import re
import sys
import time
from http.cookiejar import MozillaCookieJar

import requests
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound, TranscriptsDisabled, VideoUnavailable,
)

from config import ROOT, YOUTUBE_DIR, YOUTUBE_CHANNELS, get_logger

# Export youtube.com cookies (Netscape format) to this path to fetch as a logged-in user.
COOKIES_FILE = ROOT / "youtube_cookies.txt"

log = get_logger("youtube")
LANGS = ["hi", "en", "en-IN", "hi-IN"]
TABS = ["videos", "streams", "shorts"]


def public_ip() -> str | None:
    """Current public IP (no personal data sent). Used to notice a network switch, e.g. to a mobile hotspot."""
    try:
        return requests.get("https://api.ipify.org", timeout=10).text.strip()
    except Exception:
        return None


def _mask(ip: str | None) -> str:
    return "unknown" if not ip else "x.x." + ".".join(ip.split(".")[-2:])


class Pacer:
    """Adaptive rate limiter: slows down after every block, speeds up slowly on sustained success.
    Never gives up - cooldowns grow 30 -> 60 -> 90 -> max 120 min, but end immediately if the public IP
    changes (new network = new rate-limit budget)."""

    # Slow on purpose (user choice, 2026-11-29): ~1 request per minute avoids most blocks on this shared mobile IP.
    def __init__(self, delay=60.0, min_delay=45.0, max_delay=180.0):
        self.delay, self.min, self.max = delay, min_delay, max_delay
        self.blocks = 0
        self.streak = 0
        self.ip = public_ip()
        log.info("Public IP %s", _mask(self.ip))

    def wait(self):
        time.sleep(random.uniform(self.delay * 0.8, self.delay * 1.2))

    def success(self):
        self.streak += 1
        if self.streak >= 40:            # 40 clean fetches -> 10% faster
            self.delay = max(self.min, self.delay * 0.9)
            self.blocks = max(0, self.blocks - 1)
            self.streak = 0

    def blocked(self):
        self.blocks += 1
        self.streak = 0
        self.delay = min(self.max, self.delay * 1.5)
        minutes = min(180, 60 * self.blocks)
        log.warning("IP block #%d. Cooling down up to %d min (ends early on network change); next delay %.0fs.",
                    self.blocks, minutes, self.delay)
        end = time.time() + minutes * 60
        while time.time() < end:
            time.sleep(60)
            ip = public_ip()
            if ip and ip != self.ip:
                log.info("Network changed (%s -> %s): resuming now with a fresh budget.", _mask(self.ip), _mask(ip))
                self.ip, self.blocks, self.delay, self.streak = ip, 0, 60.0, 0
                return


PACE = Pacer()


def _session() -> requests.Session | None:
    """requests session carrying YouTube cookies from a Netscape cookies.txt export, if present."""
    if not COOKIES_FILE.exists():
        return None
    jar = MozillaCookieJar(str(COOKIES_FILE))
    jar.load(ignore_discard=True, ignore_expires=True)
    s = requests.Session()
    s.cookies = jar  # type: ignore[assignment]
    s.headers.update({"Accept-Language": "en-US,en;q=0.9,hi;q=0.8"})
    log.info("Using cookies from %s (%d cookies)", COOKIES_FILE.name, len(jar))
    return s


def list_videos(channel_url: str) -> list[dict]:
    opts = {"extract_flat": True, "quiet": True, "skip_download": True, "ignoreerrors": True}
    if COOKIES_FILE.exists():
        opts["cookiefile"] = str(COOKIES_FILE)
    videos = {}
    with yt_dlp.YoutubeDL(opts) as ydl:
        for tab in TABS:
            try:
                info = ydl.extract_info(f"{channel_url}/{tab}", download=False)
            except Exception as e:
                log.warning("%s/%s: %s", channel_url, tab, e)
                continue
            for e in (info or {}).get("entries") or []:
                if e and e.get("id"):
                    videos[e["id"]] = {
                        "id": e["id"], "title": e.get("title"), "tab": tab,
                        "duration": e.get("duration"), "views": e.get("view_count"),
                        "url": f"https://www.youtube.com/watch?v={e['id']}",
                    }
    return list(videos.values())


def fetch_transcripts(channel_dir, videos: list[dict]) -> dict:
    tdir = channel_dir / "transcripts"
    tdir.mkdir(exist_ok=True)
    missing_file = channel_dir / "no_transcript.json"
    missing = json.loads(missing_file.read_text()) if missing_file.exists() else {}
    sess = _session()
    api = YouTubeTranscriptApi(http_client=sess) if sess else YouTubeTranscriptApi()
    stats = {"fetched": 0, "skipped": 0, "none": 0, "error": 0}
    consecutive_errors = 0

    i = 0
    while i < len(videos):
        v = videos[i]
        vid = v["id"]
        out = tdir / f"{vid}.json"
        if out.exists() or vid in missing:
            stats["skipped"] += 1
            i += 1
            continue
        try:
            tlist = api.list(vid)
            try:
                tr = tlist.find_transcript(LANGS)
            except NoTranscriptFound:
                tr = next(iter(tlist))
            fetched = tr.fetch()
            out.write_text(json.dumps({
                "id": vid, "title": v.get("title"), "language": tr.language_code,
                "generated": tr.is_generated, "segments": fetched.to_raw_data(),
            }, ensure_ascii=False), encoding="utf-8")
            stats["fetched"] += 1
            consecutive_errors = 0
            PACE.success()
            i += 1
        except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable, StopIteration) as e:
            missing[vid] = type(e).__name__
            stats["none"] += 1
            i += 1
        except Exception as e:
            stats["error"] += 1
            consecutive_errors += 1
            log.warning("%s: %s", vid, str(e).splitlines()[0][:150] if str(e) else type(e).__name__)
            if consecutive_errors >= 2:
                PACE.blocked()          # long cooldown, then retry the same video
                consecutive_errors = 0
            else:
                time.sleep(60)
            continue
        if stats["fetched"] % 10 == 1 or i % 50 == 0:
            missing_file.write_text(json.dumps(missing))
            log.info("%s: %d/%d %s delay=%.0fs", channel_dir.name, i, len(videos), stats, PACE.delay)
        PACE.wait()

    missing_file.write_text(json.dumps(missing))
    return stats


STRATEGY_KW = re.compile(
    r"strateg|setup|indicator|price action|candle|pattern|support|resistance|breakout|option|scalp|"
    r"intraday|swing|trend|rsi|macd|ema|vwap|fibonacci|smc|order block|liquidity|chart|technical|"
    r"risk|stop ?loss|psycholog|backtest", re.I)


def priority(v: dict) -> tuple:
    """Captions are the scarcest resource (IP blocks). Long videos have no other way to be heard on this PC,
    while Shorts are covered by frames + local Whisper. So: long strategy videos (shortest first, more videos per
    request budget), then other long videos, then Shorts."""
    strat = bool(v.get("title") and STRATEGY_KW.search(v["title"]))
    is_short = v.get("tab") == "shorts" or (v.get("duration") or 0) <= 180
    return (is_short, not strat, v.get("duration") or 0)


def run(list_only: bool = False, relist: bool = False):
    channels = []
    for url in YOUTUBE_CHANNELS:
        name = url.rstrip("/").split("@")[-1]
        cdir = YOUTUBE_DIR / name
        cdir.mkdir(exist_ok=True)
        vfile = cdir / "videos.json"
        if relist or not vfile.exists():
            videos = list_videos(url)
            vfile.write_text(json.dumps(videos, ensure_ascii=False, indent=1), encoding="utf-8")
        else:
            videos = json.loads(vfile.read_text(encoding="utf-8"))
        log.info("%s: %d videos", name, len(videos))
        channels.append((cdir, sorted(videos, key=priority)))
    if list_only:
        return
    # Pass 1: long videos of every channel (small channels first); pass 2: Shorts.
    order = sorted(channels, key=lambda c: len(c[1]))
    for want_short in (False, True):
        for cdir, videos in order:
            part = [v for v in videos if (v.get("tab") == "shorts" or (v.get("duration") or 0) <= 180) == want_short]
            stats = fetch_transcripts(cdir, part)
            log.info("%s %s transcripts: %s", cdir.name, "shorts" if want_short else "long", stats)


if __name__ == "__main__":
    run(list_only="--list-only" in sys.argv, relist="--relist" in sys.argv)
