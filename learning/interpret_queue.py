"""Which videos are ready to be learned (understood by Claude) and which are still waiting for data.

Ready = has spoken text (YouTube captions or local speech file) AND, for Shorts, extracted frames
(Shorts teach mostly on screen). Long videos are ready with captions alone; their frames are a later bonus.
Writes data/knowledge/ready.json (biggest-value first) and prints a per-channel summary.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YT = ROOT / "data" / "youtube"
K = ROOT / "data" / "knowledge"
VDIR = K / "visual"
sys.path.insert(0, str(ROOT / "data_pipeline"))
from youtube import STRATEGY_KW  # noqa: E402


def learned_ids() -> set:
    out = set()
    for f in (K / "extracted").glob("*.json"):
        try:
            out.add(json.loads(f.read_text(encoding="utf-8")).get("key", "").split("__", 1)[-1])
        except Exception:
            pass
    return out


def frames_ok() -> set:
    st = VDIR / "_status.jsonl"
    ok = set()
    if st.exists():
        for line in st.read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(line)
                if d.get("ok"):
                    ok.add(d["id"])
            except json.JSONDecodeError:
                pass
    return ok


def audio_pending_ids() -> set:
    out = set()
    for f in (K / "extracted").glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            if d.get("audio_pending"):
                out.add(d.get("key", "").split("__", 1)[-1])
        except Exception:
            pass
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    learned, frames = learned_ids(), frames_ok()
    pending_audio = audio_pending_ids()
    upgrade = []
    ready, summary, visual_only = [], {}, []
    for vf in sorted(YT.glob("*/videos.json")):
        ch = vf.parent.name
        s = summary.setdefault(ch, {"videos": 0, "learned": 0, "ready": 0, "waiting_audio": 0, "waiting_frames": 0})
        for v in json.loads(vf.read_text(encoding="utf-8")):
            s["videos"] += 1
            vid = v["id"]
            if vid in learned:
                s["learned"] += 1
                cap_f = YT / ch / "transcripts" / f"{vid}.json"
                sp_f = VDIR / vid / "speech.json"
                if vid in pending_audio and (cap_f.exists() or sp_f.exists()):   # learned from frames, audio now here
                    upgrade.append({"channel": ch, "id": vid, "title": v.get("title"), "short": True,
                                    "captions": str(cap_f) if cap_f.exists() else None,
                                    "speech": str(sp_f) if sp_f.exists() else None, "frames_dir": str(VDIR / vid)})
                continue
            short = v.get("tab") == "shorts" or (v.get("duration") or 0) <= 180
            cap = YT / ch / "transcripts" / f"{vid}.json"
            speech = VDIR / vid / "speech.json"
            has_audio = cap.exists() or speech.exists()
            has_frames = vid in frames
            if not has_audio:
                s["waiting_audio"] += 1
                if has_frames:     # audio blocked: learn from the picture now (Shorts and long), upgrade when audio arrives
                    visual_only.append({"channel": ch, "id": vid, "title": v.get("title"), "short": short,
                                        "strategy_title": bool(v.get("title") and STRATEGY_KW.search(v["title"])),
                                        "duration": v.get("duration"), "captions": None, "speech": None,
                                        "frames_dir": str(VDIR / vid)})
                continue
            if short and not has_frames:
                s["waiting_frames"] += 1
                continue
            s["ready"] += 1
            ready.append({"channel": ch, "id": vid, "title": v.get("title"), "short": short,
                          "strategy_title": bool(v.get("title") and STRATEGY_KW.search(v["title"])),
                          "duration": v.get("duration"), "captions": str(cap) if cap.exists() else None,
                          "speech": str(speech) if speech.exists() else None,
                          "frames_dir": str(VDIR / vid) if has_frames else None})
    ready.sort(key=lambda r: (not r["strategy_title"], r["short"], -(r["duration"] or 0)))
    (K / "ready.json").write_text(json.dumps(ready, ensure_ascii=False, indent=1), encoding="utf-8")
    visual_only.sort(key=lambda r: (not r["strategy_title"], r["channel"]))
    (K / "visual_only.json").write_text(json.dumps(visual_only, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Shorts learnable from frames only (audio pending): {len(visual_only)}")
    (K / "upgrade.json").write_text(json.dumps(upgrade, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Upgrade (learned from frames, audio now available): {len(upgrade)}")
    for ch, s in summary.items():
        print(f"{ch:18s} {s}")
    print(f"ready to learn now: {len(ready)}")
    for r in ready[:40]:
        print(f"  {r['channel']:16s} {r['id']} short={r['short']} frames={'Y' if r['frames_dir'] else '-'} {str(r['title'])[:60]}")


if __name__ == "__main__":
    main()
