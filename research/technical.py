"""Multi-timeframe technical analysis with support/resistance and a risk plan.

All rules are explicit heuristics (not fitted); they are calibrated by the forward-test ledger
(research/ledger.py), not assumed accurate.
"""
import numpy as np
import pandas as pd

from .common import MARKETS


def atr_series(df: pd.DataFrame, n: int = 14) -> pd.Series:
    c = df["close"]
    tr = pd.concat([df.high - df.low, (df.high - c.shift()).abs(), (df.low - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def rsi_series(c: pd.Series, n: int = 14) -> pd.Series:
    d = c.diff()
    g = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    l = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + g / l.replace(0, np.nan))


def _ret(c: pd.Series, n: int) -> float | None:
    if len(c) <= n:
        return None
    return float(c.iloc[-1] / c.iloc[-1 - n] - 1) * 100


def _cluster(levels: list[float], tol: float) -> list[dict]:
    groups: list[list[float]] = []
    for x in sorted(levels):
        if groups and abs(x - np.mean(groups[-1])) <= tol:
            groups[-1].append(x)
        else:
            groups.append([x])
    return [{"level": float(np.mean(g)), "touches": len(g)} for g in groups]


def support_resistance(df: pd.DataFrame, atr: float, w: int = 5, lookback: int = 300) -> dict:
    sub = df.tail(lookback)
    h, l = sub.high.to_numpy(), sub.low.to_numpy()
    hi, lo = [], []
    for i in range(w, len(sub) - w):
        if h[i] == h[i - w:i + w + 1].max():
            hi.append(float(h[i]))
        if l[i] == l[i - w:i + w + 1].min():
            lo.append(float(l[i]))
    levels = _cluster(hi + lo, tol=0.8 * atr)
    close = float(df.close.iloc[-1])
    below = [x for x in levels if x["level"] < close * 0.998]
    above = [x for x in levels if x["level"] > close * 1.002]
    pick = lambda xs, f: (f([x for x in xs if x["touches"] >= 2] or xs, key=lambda x: x["level"]) if xs else None)
    return {"support": pick(below, max), "resistance": pick(above, min),
            "all": sorted(levels, key=lambda x: -x["touches"])[:8]}


def analyze(df: pd.DataFrame, bench: pd.DataFrame | None, market: str) -> dict:
    if df is None or len(df) < 260:
        return {"ok": False, "reason": "Not enough price history (need ~1 year)"}
    c, h, l, v = df.close, df.high, df.low, df.volume
    last = float(c.iloc[-1])
    atr = atr_series(df)
    atr_v = float(atr.iloc[-1])
    sma50, sma200 = c.rolling(50).mean(), c.rolling(200).mean()
    ema12, ema26 = c.ewm(span=12, adjust=False).mean(), c.ewm(span=26, adjust=False).mean()
    macd = ema12 - ema26
    hist = macd - macd.ewm(span=9, adjust=False).mean()
    rsi = float(rsi_series(c).iloc[-1])

    wk = df.resample("W-FRI").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    w_sma30 = wk.close.rolling(30).mean()
    w_close, w_ma = float(wk.close.iloc[-1]), float(w_sma30.iloc[-1])
    w_slope_up = bool(w_sma30.iloc[-1] > w_sma30.iloc[-5]) if len(wk) > 35 else False

    # relative strength vs benchmark (3m / 6m, in percentage points)
    rs63 = rs126 = None
    if bench is not None and len(bench) > 130:
        b = bench.close.reindex(df.index, method="ffill")
        b = b.dropna()
        r63s, r126s, r63b, r126b = _ret(c, 63), _ret(c, 126), _ret(b, 63), _ret(b, 126)
        rs63 = None if r63s is None or r63b is None else r63s - r63b
        rs126 = None if r126s is None or r126b is None else r126s - r126b
    rs_vals = [x for x in (rs63, rs126) if x is not None]
    rs_avg = float(np.mean(rs_vals)) if rs_vals else None

    has_vol = float(v.tail(60).sum()) > 0
    vol_ratio = acc = value20 = None
    if has_vol:
        vol_ratio = float(v.tail(20).mean() / max(v.tail(60).mean(), 1))
        d = c.diff().tail(20)
        up = float(v.tail(20)[d > 0].sum())
        dn = float(v.tail(20)[d < 0].sum())
        acc = up / (dn + 1)
        value20 = float((c * v).tail(20).mean())

    sr = support_resistance(df, atr_v)
    sup, res = sr["support"], sr["resistance"]
    ext = float((last - sma50.iloc[-1]) / atr_v)
    high52, low52 = float(h.tail(252).max()), float(l.tail(252).min())

    # ---- score (-100..100): documented heuristic weights
    parts = {}
    parts["weekly_trend"] = 25 if (w_close > w_ma and w_slope_up) else 10 if w_close > w_ma else -25 if (w_close < w_ma and not w_slope_up) else -10
    s50, s200 = float(sma50.iloc[-1]), float(sma200.iloc[-1])
    parts["daily_trend"] = 20 if last > s50 > s200 else 8 if last > s200 else -20 if last < s50 < s200 else -8
    hh, hp = float(hist.iloc[-1]), float(hist.iloc[-2])
    macd_p = 10 if (hh > 0 and hh > hp) else 4 if hh > 0 else -10 if (hh < 0 and hh < hp) else -4
    rsi_p = 5 if 50 <= rsi <= 70 else -5 if rsi > 78 else -5 if rsi < 40 else 0
    parts["momentum"] = macd_p + rsi_p
    parts["relative_strength"] = 0 if rs_avg is None else 20 if rs_avg > 5 else 8 if rs_avg > 0 else -20 if rs_avg < -5 else -8
    parts["volume"] = 0 if vol_ratio is None else (10 if vol_ratio > 1.3 and (acc or 0) > 1 else -10 if vol_ratio < 0.8 else 0)
    parts["extension"] = -10 if ext > 4 else 0
    near_res = res is not None and (res["level"] - last) < 1.0 * atr_v
    near_sup = sup is not None and (last - sup["level"]) < 1.0 * atr_v
    parts["levels"] = (-8 if near_res else 0) + (6 if near_sup else 0)
    score = float(np.clip(sum(parts.values()), -100, 100))

    # ---- long risk plan
    plan = None
    if sup is not None and 1.0 * atr_v <= (last - sup["level"] + 0.25 * atr_v) <= 3.0 * atr_v:
        stop = sup["level"] - 0.25 * atr_v
        stop_basis = "below nearest support"
    else:
        stop = last - 2.0 * atr_v
        stop_basis = "2 x ATR"
    risk = last - stop
    if risk > 0:
        t1 = res["level"] if (res is not None and (res["level"] - last) >= 1.5 * risk) else last + 3.0 * atr_v
        t1_basis = "next resistance" if (res is not None and t1 == res["level"]) else "3 x ATR"
        plan = {"entry": last, "stop": stop, "stop_basis": stop_basis, "target1": t1, "target1_basis": t1_basis,
                "target2": last + 2 * (t1 - last), "rr": (t1 - last) / risk, "risk_pct": risk / last * 100,
                "horizon_days": 20}

    age_days = int((pd.Timestamp.today().normalize() - df.index[-1].normalize()).days)
    liquid = None if value20 is None else value20 >= MARKETS.get(market, {}).get("min_value", 0)
    atr_pct = atr_v / last * 100

    return {
        "ok": True, "asof": df.index[-1], "age_days": age_days, "close": last,
        "prev_close": float(c.iloc[-2]), "change_pct": float(c.iloc[-1] / c.iloc[-2] - 1) * 100,
        "score": score, "parts": parts,
        "metrics": {"rsi": rsi, "macd_hist": hh, "sma50": s50, "sma200": s200, "atr": atr_v, "atr_pct": atr_pct,
                    "ret_1m": _ret(c, 21), "ret_3m": _ret(c, 63), "ret_6m": _ret(c, 126), "ret_12m": _ret(c, 252),
                    "rs_63": rs63, "rs_126": rs126, "rs_avg": rs_avg, "vol_ratio_20_60": vol_ratio,
                    "up_down_vol": acc, "avg_value_20d": value20, "extension_atr": ext,
                    "high52": high52, "low52": low52, "from_high52_pct": (last / high52 - 1) * 100,
                    "weekly_close": w_close, "weekly_sma30": w_ma, "weekly_slope_up": w_slope_up},
        "levels": {"support": sup, "resistance": res, "all": sr["all"]},
        "plan": plan, "liquid": liquid,
        "flags": {"weekly_up": parts["weekly_trend"] > 0, "daily_up": parts["daily_trend"] > 0,
                  "momentum_ok": hh > 0 and rsi < 75, "rs_ok": (rs_avg is not None and rs_avg > 0),
                  "volume_ok": True if vol_ratio is None else vol_ratio >= 0.9,
                  "not_extended": ext <= 4, "rr_ok": bool(plan and plan["rr"] >= 1.5),
                  "weekly_down": parts["weekly_trend"] < 0, "daily_down": parts["daily_trend"] < 0},
    }
