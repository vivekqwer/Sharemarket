"""Strategies learned from the YouTube knowledge base, enabled ONLY if the backtests proved an edge.

A strategy family is active for a market when, in data/knowledge/backtests.json, its average R beats the best
matched random baseline by > 0.05R and is itself > 0.05R with >= 200 trades. Everything else stays disabled,
no matter how often a video claims it works. Re-running learning/run_backtests.py updates this automatically.
"""
import sys

import pandas as pd

from .common import DATA, ROOT, read_json

sys.path.insert(0, str(ROOT / "learning"))
import strategies as S  # noqa: E402

MARKET_ROW = {"NSE": "NSE Nifty500", "US": "US S&P500", "SGX": "SGX STI"}
SKIP = {"random_baseline", "random_long", "random_weekly", "direct_breakout", "intraday_random",
        "intraday_pdl_sweep", "intraday_pdl_sweep_vwap"}   # controls / intraday (need 5m data)

_cache = {"mtime": 0.0, "active": {}}


def active_strategies() -> dict[str, dict[str, dict]]:
    f = DATA / "knowledge" / "backtests.json"
    if not f.exists():
        return {}
    m = f.stat().st_mtime
    if m == _cache["mtime"]:
        return _cache["active"]
    rows = read_json(f, [])
    active: dict = {}
    for mk, label in MARKET_ROW.items():
        mrows = [r for r in rows if r["market"] == label]
        for r in mrows:
            name = r["name"]
            if name in SKIP or name not in S.META:
                continue
            if r["timeframe"] == "1w":
                pool = [x["avg_r"] for x in mrows if x["name"] == "random_weekly"]
            else:
                pool = [x["avg_r"] for x in mrows if x["name"] in ("random_baseline", "random_long")]
            if not pool or r["trades"] < 200 or r["avg_r"] is None:
                continue
            edge = r["avg_r"] - max(pool)
            if edge > 0.05 and r["avg_r"] > 0.05:
                active.setdefault(mk, {})[name] = {"edge_r": round(edge, 3), "avg_r": r["avg_r"], "trades": r["trades"],
                                                   "title": S.META[name]["title"], "rule": S.META[name]["rule"]}
    _cache.update(mtime=m, active=active)
    return active


FN = {"weekly_200ma_touch": (S.weekly_200ma_touch, 40), "pdl_sweep_reversal": (S.pdl_sweep_reversal, 3),
      "equal_lows_sweep": (S.equal_lows_sweep, 3), "zone_wick_rejection": (S.zone_wick_rejection, 3),
      "fib_golden_zone": (S.fib_golden_zone, 3), "breakout_retest": (S.breakout_retest, 3)}


def signals(df: pd.DataFrame, market: str) -> dict:
    act = active_strategies().get(market, {})
    fired = []
    for name, info in act.items():
        fn = FN.get(name)
        if not fn:
            continue
        func, recent = fn
        try:
            sig = func(df)
        except Exception:
            continue
        if sig is None or sig.empty:
            continue
        pos = df.index.get_indexer([sig.index.max()])[0]
        if pos >= len(df) - recent:
            side = int(sig.iloc[-1]["side"])
            fired.append({"name": name, "title": info["title"], "side": side, "date": sig.index.max().strftime("%Y-%m-%d"),
                          "edge_r": info["edge_r"], "trades": info["trades"]})
    return {"active": [{"name": k, **v} for k, v in act.items()], "fired": fired}
