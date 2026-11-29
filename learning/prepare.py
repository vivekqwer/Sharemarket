"""Turn raw transcript JSON into compact readable text for knowledge extraction.

Output: data/knowledge/text/<channel>__<id>.txt  (one line per ~60 s, prefixed with [mm:ss])
        data/knowledge/queue.json                (transcripts not yet extracted, biggest first)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YT = ROOT / "data" / "youtube"
KDIR = ROOT / "data" / "knowledge"
TEXT = KDIR / "text"
EXTRACTED = KDIR / "extracted"


def to_text(d: dict, chunk_sec: int = 60) -> str:
    lines, buf, start = [], [], 0.0
    for s in d["segments"]:
        if s["start"] - start >= chunk_sec and buf:
            lines.append(f"[{int(start // 60):02d}:{int(start % 60):02d}] " + " ".join(buf))
            buf, start = [], s["start"]
        buf.append(s["text"].replace("\n", " ").strip())
    if buf:
        lines.append(f"[{int(start // 60):02d}:{int(start % 60):02d}] " + " ".join(buf))
    return "\n".join(lines)


def run():
    TEXT.mkdir(parents=True, exist_ok=True)
    EXTRACTED.mkdir(parents=True, exist_ok=True)
    queue = []
    for f in YT.glob("*/transcripts/*.json"):
        channel = f.parent.parent.name
        d = json.loads(f.read_text(encoding="utf-8"))
        key = f"{channel}__{d['id']}"
        out = TEXT / f"{key}.txt"
        if not out.exists():
            header = f"TITLE: {d.get('title')}\nCHANNEL: @{channel}\nVIDEO: https://www.youtube.com/watch?v={d['id']}\nLANG: {d['language']}\n\n"
            out.write_text(header + to_text(d), encoding="utf-8")
        if not (EXTRACTED / f"{key}.json").exists():
            queue.append({"key": key, "title": d.get("title"), "words": sum(len(s["text"].split()) for s in d["segments"]),
                          "text": str(out)})
    queue.sort(key=lambda q: -q["words"])
    (KDIR / "queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"{len(queue)} pending extraction, {sum(q['words'] for q in queue)} words")
    for q in queue:
        print(f"{q['words']:>6}  {q['key']}  {q['title']}")


if __name__ == "__main__":
    run()
