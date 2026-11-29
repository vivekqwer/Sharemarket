"""Counts of videos ready to learn that are NOT already handed to a helper agent (claimed in rounds/*.json).

Prints one line: "frames_only=N upgrade=N ready=N". Used by the in-session monitor.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
K = ROOT / "data" / "knowledge"


def claimed() -> set:
    ids = set()
    for f in (K / "rounds").glob("*.json"):
        try:
            ids |= {x["id"] for x in json.loads(f.read_text(encoding="utf-8"))}
        except Exception:
            pass
    return ids


def main():
    subprocess.run([sys.executable, str(ROOT / "learning" / "interpret_queue.py")], capture_output=True, text=True)
    c = claimed()

    def unclaimed(name, include_claimed_upgrades=False):
        try:
            items = json.loads((K / name).read_text(encoding="utf-8"))
        except Exception:
            return 0
        return sum(1 for x in items if x["id"] not in c)

    # an upgrade re-uses an id that was claimed for its frames-only round, so only skip ids in upgrade_* files
    up_claimed = set()
    for f in (K / "rounds").glob("upgrade_*.json"):
        up_claimed |= {x["id"] for x in json.loads(f.read_text(encoding="utf-8"))}
    try:
        upg = sum(1 for x in json.loads((K / "upgrade.json").read_text(encoding="utf-8")) if x["id"] not in up_claimed)
    except Exception:
        upg = 0
    print(f"frames_only={unclaimed('visual_only.json')} upgrade={upg} ready={unclaimed('ready.json')}")


if __name__ == "__main__":
    main()
