"""Batch research: cheap technical screen on whole universes, then full research on the shortlist.

Stage 1 (local, ~1-2 min): technical.analyze for Nifty 500 + S&P 500 + STI.
Stage 2 (network, threaded 'helpers'): news (90 d) + fundamentals + full verdict for the top candidates per market.
Output: data/research/_picks.json (dashboard), BUY verdicts appended to the forward-test ledger.
"""
import concurrent.futures as cf
import time
from datetime import datetime, timezone

from . import engine, ledger, regime as regime_mod, technical
from .common import MARKETS, RESEARCH, clean_json, load_daily, meta, universe, write_json

UNIVERSES = {"NSE": "nifty500", "US": "sp500", "SGX": "sti"}
VERDICT_ORDER = {"BUY": 0, "WATCH": 1, "EXIT": 2, "HOLD": 3, "AVOID": 4}


def screen(market: str) -> list[tuple[float, str]]:
    bench = load_daily(MARKETS[market]["bench"])
    out = []
    for t in universe(UNIVERSES[market]):
        df = load_daily(t)
        if df is None:
            continue
        try:
            r = technical.analyze(df, bench, market)
        except Exception:
            continue
        if r["ok"] and r["liquid"] is not False and r["age_days"] <= 6 and r["score"] >= 30:
            out.append((r["score"], t))
    out.sort(reverse=True)
    return out


def run(top_n: int = 60, helpers: int = 8, markets=("NSE", "US", "SGX"), log=print) -> dict:
    t0 = time.time()
    items, regimes = [], {}
    for mk in markets:
        regimes[mk] = regime_mod.regime(mk)
        cand = screen(mk)
        log(f"{mk}: {len(cand)} pass technical screen; researching top {min(top_n, len(cand))} "
            f"(regime {regimes[mk]['label']})")
        tickers = [t for _, t in cand[:top_n]]
        with cf.ThreadPoolExecutor(max_workers=helpers) as ex:
            for rep in ex.map(lambda t: _safe_analyze(t), tickers):
                if rep and rep.get("ok"):
                    items.append(rep)
    bought = 0
    for rep in items:
        if ledger.record(rep):
            bought += 1
    slim = [{"ticker": r["ticker"], "symbol": r["symbol"], "name": r["name"], "market": r["market"],
             "verdict": r["verdict"], "conviction": r["conviction"], "close": r["close"], "change_pct": r["change_pct"],
             "plan": r["plan"], "headline": r["headline"], "checks_summary": r["checks_summary"],
             "blockers": r["blockers"], "news_n": r["news"]["n"], "news_score": r["news"]["score"],
             "asof": r["asof"], "generated": r["generated"]} for r in items]
    slim.sort(key=lambda x: (VERDICT_ORDER[x["verdict"]], -x["conviction"]))
    summary = {"generated": datetime.now(timezone.utc).isoformat(), "regimes": regimes, "items": slim,
               "counts": {v: sum(1 for x in slim if x["verdict"] == v) for v in VERDICT_ORDER},
               "new_ledger_entries": bought, "seconds": round(time.time() - t0)}
    write_json(RESEARCH / "_picks.json", summary)
    log(f"done in {summary['seconds']}s: {summary['counts']}, ledger +{bought}")
    return summary


def _safe_analyze(t):
    try:
        return engine.analyze(t, fetch=True)
    except Exception as e:  # one bad ticker must never kill the batch
        return {"ok": False, "ticker": t, "error": repr(e)[:200]}


if __name__ == "__main__":
    import sys
    run(top_n=int(sys.argv[1]) if len(sys.argv) > 1 else 60)
