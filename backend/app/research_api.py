"""Research API: gated recommendations, per-stock research reports, forward-test track record, worker status."""
import sys
import threading

from fastapi import APIRouter, Depends, HTTPException

from .auth import admin_user, current_user
from .db import User
from .settings import ROOT

sys.path.insert(0, str(ROOT))
from research import engine, ledger                                    # noqa: E402
from research.common import MARKETS, RESEARCH, market_of, read_json    # noqa: E402

router = APIRouter(prefix="/api", tags=["research"])
_locks: dict[str, threading.Lock] = {}


@router.get("/research/picks")
def picks(user: User = Depends(current_user)):
    return read_json(RESEARCH / "_picks.json", {"items": [], "regimes": {}, "counts": {}, "generated": None})


@router.get("/research/track-record")
def track_record(user: User = Depends(current_user)):
    return ledger.track_record()


@router.get("/research/stock/{ticker}")
def research_stock(ticker: str, refresh: bool = False, user: User = Depends(current_user)):
    if market_of(ticker) not in MARKETS:
        raise HTTPException(400, "Research supports stocks on NSE, US and SGX (not indices or commodities).")
    rep = engine.cached(ticker, max_age_hours=0.5 if refresh else 12)
    if rep:
        return rep
    lock = _locks.setdefault(ticker, threading.Lock())
    with lock:                                   # one computation per ticker at a time
        rep = engine.cached(ticker, max_age_hours=0.1)
        if rep:
            return rep
        rep = engine.analyze(ticker, fetch=True, force=refresh)
    if not rep.get("ok"):
        raise HTTPException(404, rep.get("error", "Could not analyse this ticker"))
    return rep


@router.get("/system/workers")
def workers(user: User = Depends(admin_user)):
    return read_json(ROOT / "data" / "workers" / "status.json", {"jobs": {}, "updated": None})
