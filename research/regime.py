"""Market regime from the benchmark index and its volatility index."""
import pandas as pd

from .common import MARKETS, load_daily


def regime(market: str) -> dict:
    cfg = MARKETS[market]
    b = load_daily(cfg["bench"])
    if b is None or len(b) < 220:
        return {"label": "unknown", "score": 0, "detail": ["Benchmark data unavailable"], "bench": cfg["bench"]}
    c = b.close
    s50, s200 = c.rolling(50).mean().iloc[-1], c.rolling(200).mean().iloc[-1]
    last = float(c.iloc[-1])
    up_trend = last > s200
    strong = last > s50 > s200
    ret20 = float(c.iloc[-1] / c.iloc[-21] - 1) * 100
    detail = [f"{cfg['bench']} {'above' if up_trend else 'below'} its 200-day average",
              f"20-day return {ret20:+.1f}%"]
    vix = load_daily(cfg["vix"])
    vix_last = vix_spike = None
    if vix is not None and len(vix) > 40:
        vix_last = float(vix.close.iloc[-1])
        vix_spike = bool(vix_last > 1.3 * vix.close.tail(20).mean() and vix_last > cfg["vix_hi"])
        detail.append(f"{cfg['vix']} {vix_last:.1f} (high-vol threshold {cfg['vix_hi']:.0f})")
    high_vol = vix_last is not None and vix_last >= cfg["vix_hi"]
    if (not up_trend) or vix_spike:
        label, score = "risk-off", -1
    elif strong and not high_vol:
        label, score = "risk-on", 1
    else:
        label, score = "neutral", 0
    return {"label": label, "score": score, "detail": detail, "bench": cfg["bench"], "vix": vix_last,
            "bench_close": last, "asof": b.index[-1].strftime("%Y-%m-%d")}
