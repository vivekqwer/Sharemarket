"""Technical signal engine.

For every ticker with daily data: compute indicators, a composite score (-100..100),
BUY/SELL/HOLD, ATR-based entry/stop-loss/target, and an honest historical hit rate
(how often the same signal was right 10 trading days later over the last 3 years).

Output: data/signals.parquet (one row per ticker).
"""
import json
from datetime import datetime, timezone

import numpy as np
import pandas as pd

from config import DAILY_DIR, DATA, get_logger
import symbols

log = get_logger("signals")

UNIVERSES = ("indices", "nse", "sp500", "sti")
HORIZON = 10          # trading days used to judge a signal
BUY_T, SELL_T = 30, -30
LOOKBACK_TEST = 750   # ~3 years for hit-rate


def indicators(df: pd.DataFrame) -> pd.DataFrame:
    c, h, l, v = df["close"], df["high"], df["low"], df["volume"]
    out = pd.DataFrame(index=df.index)
    out["close"] = c
    out["sma20"] = c.rolling(20).mean()
    out["sma50"] = c.rolling(50).mean()
    out["sma200"] = c.rolling(200).mean()
    ema12, ema26 = c.ewm(span=12, adjust=False).mean(), c.ewm(span=26, adjust=False).mean()
    out["macd"] = ema12 - ema26
    out["macd_signal"] = out["macd"].ewm(span=9, adjust=False).mean()
    out["macd_hist"] = out["macd"] - out["macd_signal"]
    delta = c.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    out["rsi"] = 100 - 100 / (1 + gain / loss.replace(0, np.nan))
    std20 = c.rolling(20).std()
    out["bb_upper"] = out["sma20"] + 2 * std20
    out["bb_lower"] = out["sma20"] - 2 * std20
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    out["atr"] = tr.ewm(alpha=1 / 14, adjust=False).mean()
    out["vol_ratio"] = v / v.rolling(20).mean()
    out["high52"] = h.rolling(252, min_periods=50).max()
    out["low52"] = l.rolling(252, min_periods=50).min()
    return out


def score(ind: pd.DataFrame) -> pd.Series:
    c = ind["close"]
    s = pd.Series(0.0, index=ind.index)
    # Trend (30)
    up = (c > ind["sma50"]) & (ind["sma50"] > ind["sma200"])
    dn = (c < ind["sma50"]) & (ind["sma50"] < ind["sma200"])
    s += np.where(up, 30, np.where(dn, -30, np.where(c > ind["sma50"], 10, -10)))
    # Momentum (25)
    hist, prev = ind["macd_hist"], ind["macd_hist"].shift()
    s += np.where((hist > 0) & (hist > prev), 25, np.where((hist < 0) & (hist < prev), -25,
                  np.where(hist > 0, 8, -8)))
    # RSI (20)
    r = ind["rsi"]
    s += np.where(r < 30, 20, np.where(r > 75, -20, np.where(r.between(50, 70), 10,
                  np.where(r.between(30, 45), -10, 0))))
    # Bollinger (10)
    s += np.where(c < ind["bb_lower"], 10, np.where(c > ind["bb_upper"], -10, 0))
    # Golden / death cross in last 5 days (15)
    above = (ind["sma50"] > ind["sma200"]).astype(int)
    cross = above.diff().rolling(5).sum()
    s += np.where(cross > 0, 15, np.where(cross < 0, -15, 0))
    # Volume confirmation: amplify by 20% on high volume
    s = np.where(ind["vol_ratio"] > 1.5, s * 1.2, s)
    return pd.Series(np.clip(s, -100, 100), index=ind.index)


def hit_rate(ind: pd.DataFrame, sc: pd.Series, side: str) -> tuple[float | None, int]:
    fwd = ind["close"].shift(-HORIZON) / ind["close"] - 1
    window = slice(-LOOKBACK_TEST - HORIZON, -HORIZON)
    s, f = sc.iloc[window], fwd.iloc[window]
    mask = s >= BUY_T if side == "BUY" else s <= SELL_T
    n = int(mask.sum())
    if n < 10:
        return None, n
    wins = (f[mask] > 0) if side == "BUY" else (f[mask] < 0)
    return round(float(wins.mean()) * 100, 1), n


def analyse(df: pd.DataFrame) -> dict | None:
    df = df.dropna(subset=["close"])
    if len(df) < 210:
        return None
    ind = indicators(df)
    sc = score(ind)
    last, prev = ind.iloc[-1], ind.iloc[-2]
    val = float(sc.iloc[-1])
    signal = "BUY" if val >= BUY_T else "SELL" if val <= SELL_T else "HOLD"
    atr = float(last["atr"])
    close = float(last["close"])
    if signal == "SELL":
        sl, tgt = close + 1.5 * atr, close - 3 * atr
    else:
        sl, tgt = close - 1.5 * atr, close + 3 * atr
    hr, n = hit_rate(ind, sc, signal) if signal != "HOLD" else (None, 0)
    reasons = []
    if close > last["sma50"] > last["sma200"]:
        reasons.append("Uptrend: price > SMA50 > SMA200")
    elif close < last["sma50"] < last["sma200"]:
        reasons.append("Downtrend: price < SMA50 < SMA200")
    if last["macd_hist"] > 0 and last["macd_hist"] > prev["macd_hist"]:
        reasons.append("MACD momentum rising")
    elif last["macd_hist"] < 0 and last["macd_hist"] < prev["macd_hist"]:
        reasons.append("MACD momentum falling")
    if last["rsi"] < 30:
        reasons.append(f"RSI oversold ({last['rsi']:.0f})")
    elif last["rsi"] > 75:
        reasons.append(f"RSI overbought ({last['rsi']:.0f})")
    if last["vol_ratio"] > 1.5:
        reasons.append(f"High volume ({last['vol_ratio']:.1f}x avg)")
    if close < last["bb_lower"]:
        reasons.append("Below lower Bollinger band")
    elif close > last["bb_upper"]:
        reasons.append("Above upper Bollinger band")

    def r(x):
        return None if pd.isna(x) else round(float(x), 2)

    return {
        "date": df.index[-1].strftime("%Y-%m-%d"),
        "close": r(close), "prev_close": r(prev["close"]),
        "change_pct": r((close / prev["close"] - 1) * 100),
        "score": round(val, 1), "signal": signal,
        "strength": "STRONG" if abs(val) >= 60 else "NORMAL" if signal != "HOLD" else "",
        "entry": r(close), "stop_loss": r(sl) if signal != "HOLD" else None,
        "target": r(tgt) if signal != "HOLD" else None,
        "hit_rate": hr, "hit_samples": n,
        "rsi": r(last["rsi"]), "macd_hist": r(last["macd_hist"]),
        "sma50": r(last["sma50"]), "sma200": r(last["sma200"]), "atr": r(atr),
        "vol_ratio": r(last["vol_ratio"]), "high52": r(last["high52"]), "low52": r(last["low52"]),
        "reasons": json.dumps(reasons),
    }


def run():
    rows = []
    for u in UNIVERSES:
        meta = symbols.load(u).set_index("yahoo")
        folder = DAILY_DIR / u
        if not folder.exists():
            continue
        for f in folder.glob("*.parquet"):
            try:
                df = pd.read_parquet(f)
                res = analyse(df)
            except Exception as e:
                log.warning("%s: %s", f.name, e)
                continue
            if not res:
                continue
            ticker = f.stem.replace("IDX_", "^")
            if ticker not in meta.index:
                ticker = ticker.replace("_", "=")  # USDINR=X etc
            m = meta.loc[ticker] if ticker in meta.index else None
            res.update({
                "ticker": ticker, "universe": u,
                "symbol": m["symbol"] if m is not None else ticker,
                "name": m["name"] if m is not None else ticker,
                "industry": m.get("industry") if m is not None and "industry" in m else None,
                "market": m["market"] if m is not None else u,
            })
            rows.append(res)
        log.info("%s: %d analysed", u, sum(1 for x in rows if x["universe"] == u))
    out = pd.DataFrame(rows)
    out["generated"] = datetime.now(timezone.utc).isoformat()
    out.to_parquet(DATA / "signals.parquet", index=False)
    log.info("signals written: %d rows | %s", len(out), out["signal"].value_counts().to_dict())


if __name__ == "__main__":
    run()
