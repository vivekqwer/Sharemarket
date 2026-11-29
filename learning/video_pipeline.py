"""End-to-end visual + audio pipeline for every video of the configured channels (resumable).

For each video (priority: strategy-titled first, Shorts before long videos because they are cheap):
  - Shorts (<= 3 min): frames every 1.5 s + scene changes, audio via local Whisper  -> storyboard.md
  - Long videos      : frames every 10 s + scene changes; audio from YouTube captions if already fetched
                       (data/youtube/<ch>/transcripts), else Whisper only when --whisper-long is given
                       (i3 CPU: ~1x real-time, so long-video Whisper is opt-in).
Outputs land in data/knowledge/visual/<id>/ and a status line in data/knowledge/visual/_status.jsonl.
Interpretation (turning storyboards into knowledge JSON) is a separate step done by Claude.

Usage: python video_pipeline.py [--limit N] [--shorts-only] [--whisper-long] [--channel NAME]
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data_pipeline"))
import visual                      # noqa: E402
from youtube import priority, STRATEGY_KW   # noqa: E402

NO_AUDIO = False

ROOT = Path(__file__).resolve().parent.parent
YT = ROOT / "data" / "youtube"
STATUS = visual.VDIR / "_status.jsonl"


def done_ids() -> set:
    if not STATUS.exists():
        return set()
    out = set()
    for line in STATUS.read_text(encoding="utf-8").splitlines():
        try:
            d = json.loads(line)
            if d.get("ok"):
                out.add(d["id"])
        except json.JSONDecodeError:
            pass
    return out


def caption_speech(channel: str, vid: str) -> list[dict] | None:
    f = YT / channel / "transcripts" / f"{vid}.json"
    if not f.exists():
        return None
    segs = json.loads(f.read_text(encoding="utf-8"))["segments"]
    return [{"start": round(s["start"], 1), "end": round(s["start"] + s.get("duration", 2), 1), "text": s["text"]} for s in segs]


def process(channel: str, v: dict, whisper_long: bool) -> dict:
    vid, dur = v["id"], v.get("duration") or 0
    short = v.get("tab") == "shorts" or dur <= 180
    out = visual.VDIR / vid
    out.mkdir(parents=True, exist_ok=True)
    if not (out / "speech.json").exists() and not short:
        cap = caption_speech(channel, vid)
        if cap:
            (out / "speech.json").write_text(json.dumps(cap, ensure_ascii=False), encoding="utf-8")
    use_whisper = (short or whisper_long) and not NO_AUDIO
    meta = visual.run(vid, every=1.5 if short else 10, max_h=720 if short else 480,
                      audio=use_whisper and not (out / "speech.json").exists())
    meta["channel_key"] = channel
    meta["short"] = short
    return meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--shorts-only", action="store_true")
    ap.add_argument("--whisper-long", action="store_true")
    ap.add_argument("--channel")
    ap.add_argument("--priority", action="store_true",
                    help="only strategy-titled videos; tiers: <=3 min, 3-20 min, >20 min; channels interleaved")
    ap.add_argument("--no-audio", action="store_true", help="frames only (audio from captions if already fetched)")
    ap.add_argument("--tier", type=int, default=0, help="with --priority: 1=<=3min 2=3-20min 3=>20min (0=all)")
    ap.add_argument("--shard", default="", help="k/N: this helper only takes videos whose id hashes to k of N")
    ap.add_argument("--pause", type=float, default=8, help="average seconds to wait between videos (gentler on PC/data)")
    a = ap.parse_args()
    global NO_AUDIO
    NO_AUDIO = a.no_audio
    sys.stdout.reconfigure(encoding="utf-8")

    queue = []
    for vf in YT.glob("*/videos.json"):
        ch = vf.parent.name
        if a.channel and ch != a.channel:
            continue
        for v in json.loads(vf.read_text(encoding="utf-8")):
            if a.shorts_only and v.get("tab") != "shorts":
                continue
            if a.priority and not (v.get("title") and STRATEGY_KW.search(v["title"])):
                continue
            queue.append((ch, v))
    done = done_ids()
    queue = [q for q in queue if q[1]["id"] not in done]
    if a.shard:                                   # parallel helpers split the work without overlap
        k, n = (int(x) for x in a.shard.split("/"))
        import zlib
        queue = [q for q in queue if zlib.crc32(q[1]["id"].encode()) % n == k]
    if a.priority:
        def tier(v):
            d = v.get("duration") or 0
            return 1 if d <= 180 else 2 if d <= 1200 else 3
        if a.tier:
            queue = [q for q in queue if tier(q[1]) == a.tier]
        # interleave channels inside each tier so every channel gets coverage early
        per = {}
        for ch, v in sorted(queue, key=lambda cv: cv[1].get("duration") or 0):
            per.setdefault((tier(v), ch), []).append((ch, v))
        ordered = []
        for t in (1, 2, 3):
            lists = [per[k] for k in sorted(per) if k[0] == t]
            while any(lists):
                for l in lists:
                    if l:
                        ordered.append(l.pop(0))
        queue = ordered
    else:
        queue.sort(key=lambda cv: (priority(cv[1])[1], cv[1].get("tab") != "shorts", cv[1].get("duration") or 0))
    print(f"{len(queue)} videos pending", flush=True)

    n, fails = 0, 0
    for ch, v in queue:
        t0 = time.time()
        try:
            meta = process(ch, v, a.whisper_long)
            rec = {"id": v["id"], "channel": ch, "ok": True, "frames": len(meta.get("frames", [])),
                   "speech": (visual.VDIR / v["id"] / "speech.json").exists(), "secs": round(time.time() - t0)}
            fails = 0
        except Exception as e:
            rec = {"id": v["id"], "channel": ch, "ok": False, "error": repr(e)[:300]}
            fails += 1
        with STATUS.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(json.dumps(rec, ensure_ascii=False), flush=True)
        n += 1
        if a.limit and n >= a.limit:
            break
        if fails >= 3:                       # likely YouTube rate limit on downloads
            print("3 failures in a row - cooling down 30 min", flush=True)
            time.sleep(1800)
            fails = 0
        time.sleep(random.uniform(a.pause * 0.6, a.pause * 1.4))


if __name__ == "__main__":
    main()
