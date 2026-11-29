"""Knowledge API: learning coverage per channel, learned strategies with backtests, principles."""
import json
import re
from collections import defaultdict

from fastapi import APIRouter, Depends

from .auth import current_user
from .db import User
from .settings import DATA, ROOT

router = APIRouter(prefix="/api/knowledge", tags=["knowledge"])

YT = DATA / "youtube"
KDIR = DATA / "knowledge"
VDIR = KDIR / "visual"
EXTRACTED = KDIR / "extracted"


def _json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def _extracted() -> list[dict]:
    return [d for f in sorted(EXTRACTED.glob("*.json")) if (d := _json(f, None))]


@router.get("/coverage")
def coverage(user: User = Depends(current_user)):
    visual_ok = set()
    status = VDIR / "_status.jsonl"
    if status.exists():
        for line in status.read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(line)
                if d.get("ok"):
                    visual_ok.add(d["id"])
            except json.JSONDecodeError:
                pass
    learned = {d["key"].split("__", 1)[1] for d in _extracted() if "__" in d.get("key", "")}
    out = []
    for vf in sorted(YT.glob("*/videos.json")):
        ch = vf.parent.name
        vids = _json(vf, [])
        ids = {v["id"] for v in vids}
        captions = {f.stem for f in (vf.parent / "transcripts").glob("*.json")} if (vf.parent / "transcripts").exists() else set()
        audio = {i for i in ids if (VDIR / i / "speech.json").exists()} | (captions & ids)
        out.append({
            "channel": ch, "videos": len(ids),
            "shorts": sum(1 for v in vids if v.get("tab") == "shorts"),
            "hours": round(sum((v.get("duration") or 0) for v in vids) / 3600, 1),
            "audio": len(audio), "visual": len(visual_ok & ids), "learned": len(learned & ids),
        })
    return {"channels": out}


@router.get("/strategies")
def strategies(user: User = Depends(current_user)):
    meta = _json(KDIR / "strategy_meta.json", {})
    bts = _json(KDIR / "backtests.json", [])
    by_name = defaultdict(list)
    for r in bts:
        by_name[r["name"]].append(r)
    cards = []
    titles = {d["key"].split("__", 1)[1]: d.get("title") for d in _extracted() if "__" in d.get("key", "")}
    for name, m in meta.items():
        rows = by_name.get(name, [])
        cards.append({
            "name": name, **m,
            "sources": [{"id": s, "title": titles.get(s, s), "url": f"https://www.youtube.com/watch?v={s}"} for s in m.get("sources", [])],
            "backtests": rows,
        })
    baselines = [r for r in bts if r["name"] in ("random_baseline", "random_long", "intraday_random", "random_weekly")]
    raw = [s for d in _extracted() for s in d.get("strategies", [])]
    return {"cards": cards, "baselines": baselines, "extracted_total": len(raw),
            "extracted_testable": sum(1 for s in raw if s.get("testable"))}


@router.get("/principles")
def principles(user: User = Depends(current_user)):
    seen, out = set(), defaultdict(list)
    for d in _extracted():
        vid = d.get("key", "").split("__", 1)[-1]
        for field in ("risk_management", "psychology", "system_ideas"):
            for x in d.get(field, []) or []:
                k = re.sub(r"\W+", " ", str(x).lower()).strip()[:70]
                if k and k not in seen:
                    seen.add(k)
                    out[field].append({"text": str(x), "video": vid, "title": d.get("title")})
    return out


@router.get("/videos")
def videos(user: User = Depends(current_user)):
    rows = []
    for d in _extracted():
        vid = d.get("key", "").split("__", 1)[-1]
        rows.append({"id": vid, "title": d.get("title"), "type": d.get("video_type"), "usefulness": d.get("usefulness"),
                     "summary": d.get("summary"), "strategies": len(d.get("strategies", [])),
                     "method": d.get("method", "transcript"), "url": f"https://www.youtube.com/watch?v={vid}"})
    rows.sort(key=lambda r: -(r["usefulness"] or 0))
    return rows
