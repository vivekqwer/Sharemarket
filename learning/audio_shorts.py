"""Local speech-to-text for priority Shorts whose YouTube captions are blocked.

Why: YouTube's caption endpoint keeps blocking this (shared mobile) IP, but the media servers still serve audio.
All 405 priority Shorts together are only ~25 minutes of audio, so local Whisper is feasible even on a slow PC.
Quality caveat: Whisper 'small' on Hindi with background music is rough; frames carry much of the lesson anyway.

For each priority Short that already has frames, no captions and no speech.json:
  download audio (~0.5 MB) -> Whisper small (CPU, int8) -> speech.json + storyboard.md
Resumable; status lines in data/knowledge/visual/_audio_status.jsonl.
Usage: python learning/audio_shorts.py [--limit N]
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data_pipeline"))
import visual                       # noqa: E402
from video_pipeline import done_ids  # noqa: E402
from youtube import STRATEGY_KW      # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
YT = ROOT / "data" / "youtube"
STATUS = visual.VDIR / "_audio_status.jsonl"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    frames = done_ids()
    queue = []
    for vf in YT.glob("*/videos.json"):
        ch = vf.parent.name
        for v in json.loads(vf.read_text(encoding="utf-8")):
            vid = v["id"]
            short = v.get("tab") == "shorts" or (v.get("duration") or 0) <= 180
            if not short or vid not in frames:
                continue
            if not (v.get("title") and STRATEGY_KW.search(v["title"])):
                continue
            if (YT / ch / "transcripts" / f"{vid}.json").exists() or (visual.VDIR / vid / "speech.json").exists():
                continue
            queue.append((ch, v))
    print(f"{len(queue)} Shorts need local audio", flush=True)
    n = 0
    for ch, v in queue:
        t0 = time.time()
        try:
            visual.run(v["id"], every=1.5, audio=True)
            sp = json.loads((visual.VDIR / v["id"] / "speech.json").read_text(encoding="utf-8"))
            rec = {"id": v["id"], "channel": ch, "ok": True, "segments": len(sp), "secs": round(time.time() - t0)}
        except Exception as e:
            rec = {"id": v["id"], "channel": ch, "ok": False, "error": repr(e)[:200]}
        with STATUS.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(json.dumps(rec, ensure_ascii=False), flush=True)
        n += 1
        if a.limit and n >= a.limit:
            break


if __name__ == "__main__":
    main()
