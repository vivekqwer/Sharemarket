"""Split unclaimed ready videos into round files for helper agents (5 per round) and print their names.

frames-only -> data/knowledge/rounds/round_NN.json
audio now available for a frames-only video -> upgrade_NN.json
audio (+frames for Shorts) ready, never learned -> ready_NN.json
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
K = ROOT / "data" / "knowledge"
R = K / "rounds"
sys.path.insert(0, str(ROOT / "learning"))
from queue_status import claimed  # noqa: E402

KEEP = ("channel", "id", "title", "short", "frames_dir", "captions", "speech")


def _next(prefix: str) -> int:
    nums = [int(f.stem.split("_")[1]) for f in R.glob(f"{prefix}_*.json")]
    return (max(nums) + 1) if nums else 1


def _write(prefix: str, items: list, size: int) -> list[str]:
    names, n = [], _next(prefix)
    for i in range(0, len(items), size):
        name = f"{prefix}_{n:02d}"
        (R / f"{name}.json").write_text(json.dumps([{k: x.get(k) for k in KEEP} for x in items[i:i + size]],
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
        names.append(name)
        n += 1
    return names


def main():
    subprocess.run([sys.executable, str(ROOT / "learning" / "interpret_queue.py")], capture_output=True)
    c = claimed()
    load = lambda f: json.loads((K / f).read_text(encoding="utf-8")) if (K / f).exists() else []
    up_claimed = set()
    for f in R.glob("upgrade_*.json"):
        up_claimed |= {x["id"] for x in json.loads(f.read_text(encoding="utf-8"))}
    vis = [x for x in load("visual_only.json") if x["id"] not in c]
    rdy = [x for x in load("ready.json") if x["id"] not in c]
    upg = [x for x in load("upgrade.json") if x["id"] not in up_claimed]
    out = {"round": _write("round", vis, 5), "ready": _write("ready", rdy, 5), "upgrade": _write("upgrade", upg, 5)}
    print(json.dumps(out))


if __name__ == "__main__":
    main()
