"""Strategy families codified from the YouTube knowledge base (knowledge/strategies.md).

Each function: df (OHLCV, ascending index) -> DataFrame[side, stop, target] on signal bars.
Sources are video keys from knowledge/index.json.
"""
import numpy as np
import pandas as pd

RR = 2.0


def atr(df, n=14):
    c = df["close"]
    tr = pd.concat([df.high - df.low, (df.high - c.shift()).abs(), (df.low - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def _frame(mask, side, stop, entry_ref, rr=RR):
    risk = (entry_ref - stop) * side
    tgt = entry_ref + side * rr * risk
    out = pd.DataFrame({"side": side, "stop": stop, "target": tgt})
    return out[mask & (risk > 0)]


def _both(long_df, short_df):
    return pd.concat([long_df, short_df]).sort_index()


# ---------------------------------------------------------------- daily families
def pdl_sweep_reversal(df, rr=RR):
    """Prior-day low/high liquidity sweep + close back inside with a rejection candle.
    Sources: iTWMIaqYLJg, rWBH5R8myU4, IOBoaM71MUA, UjAUyTUgG-I, vQ33R1JwjFs, qx16jIz1qjo (visual)."""
    a = atr(df)
    pl, ph = df.low.shift(), df.high.shift()
    long_m = (df.low < pl) & (df.close > pl) & (df.close > df.open)
    short_m = (df.high > ph) & (df.close < ph) & (df.close < df.open)
    return _both(_frame(long_m, 1, df.low - 0.1 * a, df.close, rr), _frame(short_m, -1, df.high + 0.1 * a, df.close, rr))


def equal_lows_sweep(df, look=40, touches=3, rr=RR):
    """Obvious multi-touch level (>=3 equal lows/highs) swept, close back inside = stop-hunt reversal.
    Sources: -0LWyewSWzw (visual SMC trap), mb0AeY9YyPg (3+ turning points), IOBoaM71MUA."""
    a = atr(df)
    tol = 0.25 * a
    lvl_lo = df.low.shift().rolling(look).min()
    lvl_hi = df.high.shift().rolling(look).max()
    lo_touch = sum(((df.low.shift(k) - lvl_lo).abs() <= tol) for k in range(1, look + 1))
    hi_touch = sum(((df.high.shift(k) - lvl_hi).abs() <= tol) for k in range(1, look + 1))
    long_m = (lo_touch >= touches) & (df.low < lvl_lo) & (df.close > lvl_lo)
    short_m = (hi_touch >= touches) & (df.high > lvl_hi) & (df.close < lvl_hi)
    return _both(_frame(long_m, 1, df.low - 0.1 * a, df.close, rr), _frame(short_m, -1, df.high + 0.1 * a, df.close, rr))


def zone_wick_rejection(df, look=60, rr=RR):
    """Touch of a 3+ turning-point zone with a long rejection wick (wick >= 2x body).
    Source: mb0AeY9YyPg 'How to read charts like a professional'."""
    a = atr(df)
    body = (df.close - df.open).abs()
    lw = df[["open", "close"]].min(axis=1) - df.low
    uw = df.high - df[["open", "close"]].max(axis=1)
    swing_lo = (df.low < df.low.shift(1)) & (df.low < df.low.shift(-1))
    swing_hi = (df.high > df.high.shift(1)) & (df.high > df.high.shift(-1))
    # turning points known only after the next bar -> shift by 1 more to avoid look-ahead
    sl_vals = df.low.where(swing_lo).shift(1)
    sh_vals = df.high.where(swing_hi).shift(1)
    near_lo = sum(((sl_vals.shift(k) - df.low).abs() <= 0.3 * a).fillna(False) for k in range(1, look))
    near_hi = sum(((sh_vals.shift(k) - df.high).abs() <= 0.3 * a).fillna(False) for k in range(1, look))
    long_m = (near_lo >= 3) & (lw >= 2 * body) & (lw > 0.4 * a)
    short_m = (near_hi >= 3) & (uw >= 2 * body) & (uw > 0.4 * a)
    return _both(_frame(long_m, 1, df.low - 0.1 * a, df.close, rr), _frame(short_m, -1, df.high + 0.1 * a, df.close, rr))


def fib_golden_zone(df, swing=20, rr=None):
    """Pullback into 50-61.8% of the last impulse in trend, bullish/bearish confirmation candle; target swing extreme.
    Sources: 3gj7MbZ0vHs (Fibonacci masterclass), 6npzNWbL9CY, 37uPX6Li-xE (OTE)."""
    a = atr(df)
    hi, lo = df.high.rolling(swing).max().shift(), df.low.rolling(swing).min().shift()
    hi_pos = df.high.rolling(swing).apply(np.argmax, raw=True).shift()
    lo_pos = df.low.rolling(swing).apply(np.argmin, raw=True).shift()
    up_leg = lo_pos < hi_pos                     # low came before high -> bullish impulse
    rng = hi - lo
    f50, f618, f786 = hi - 0.5 * rng, hi - 0.618 * rng, hi - 0.786 * rng
    trend_up = df.close > df.close.rolling(100).mean()
    long_m = up_leg & trend_up & (df.low <= f50) & (df.low >= f786) & (df.close > df.open) & (df.close > f618) & (rng > 2 * a)
    s50, s618, s786 = lo + 0.5 * rng, lo + 0.618 * rng, lo + 0.786 * rng
    trend_dn = df.close < df.close.rolling(100).mean()
    short_m = (~up_leg) & trend_dn & (df.high >= s50) & (df.high <= s786) & (df.close < df.open) & (df.close < s618) & (rng > 2 * a)
    L = pd.DataFrame({"side": 1, "stop": f786 - 0.1 * a, "target": hi})[long_m & (df.close < hi)]
    S = pd.DataFrame({"side": -1, "stop": s786 + 0.1 * a, "target": lo})[short_m & (df.close > lo)]
    return _both(L, S)


def breakout_retest(df, look=20, wait=10, rr=RR):
    """Break of N-bar high, then retest of the broken level holding -> long (never the direct breakout).
    Sources: T04vDiuAG4w (VWAP lesson), UjAUyTUgG-I, YEmDA434atA (crude retest), 37uPX6Li-xE."""
    a = atr(df)
    lvl = df.high.rolling(look).max().shift()
    brk = df.close > lvl
    lvl_at_brk = lvl.where(brk).ffill(limit=wait)
    since = brk.astype(int).groupby((~brk).cumsum()).cumsum()  # not used; keep simple
    recent_brk = brk.shift(1).rolling(wait).max().fillna(0).astype(bool)
    long_m = recent_brk & ~brk.shift(0).fillna(False) & (df.low <= lvl_at_brk + 0.2 * a) & (df.close > lvl_at_brk) & (df.close > df.open)
    lvl_d = df.low.rolling(look).min().shift()
    brk_d = df.close < lvl_d
    lvl_d_at = lvl_d.where(brk_d).ffill(limit=wait)
    recent_d = brk_d.shift(1).rolling(wait).max().fillna(0).astype(bool)
    short_m = recent_d & (df.high >= lvl_d_at - 0.2 * a) & (df.close < lvl_d_at) & (df.close < df.open)
    return _both(_frame(long_m, 1, df.low - 0.1 * a, df.close, rr), _frame(short_m, -1, df.high + 0.1 * a, df.close, rr))


def direct_breakout(df, look=20, rr=RR):
    """Control for breakout_retest: buy the breakout candle itself (videos say NOT to)."""
    a = atr(df)
    lvl = df.high.rolling(look).max().shift()
    lvl_d = df.low.rolling(look).min().shift()
    long_m = df.close > lvl
    short_m = df.close < lvl_d
    return _both(_frame(long_m, 1, df.close - 1.5 * a, df.close, rr), _frame(short_m, -1, df.close + 1.5 * a, df.close, rr))


def weekly_200ma_touch(df):
    """Weekly candle touches 200-week MA and closes above -> long-term buy. Sources: 03vmP-pS7AY, kbYrqnsQK2E."""
    w = df.resample("W-FRI").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    ma = w.close.rolling(200).mean()
    m = (w.low <= ma) & (w.close > ma)
    sig = pd.DataFrame({"side": 1, "stop": w.close * 0.80, "target": np.nan})[m]
    # map weekly signal to the last daily bar of that week
    idx = df.index.searchsorted(sig.index, side="right") - 1
    sig.index = df.index[np.clip(idx, 0, len(df) - 1)]
    return sig[~sig.index.duplicated()]


def random_baseline(df, every=10, rr=RR):
    """Random-time entries with the same ATR stop/2R target, both sides by trend sign. Benchmark."""
    a = atr(df)
    m = pd.Series(np.arange(len(df)) % every == 0, index=df.index)
    up = df.close > df.close.rolling(50).mean()
    return _both(_frame(m & up, 1, df.close - 1.5 * a, df.close, rr), _frame(m & ~up, -1, df.close + 1.5 * a, df.close, rr))


def _rsi(c, n=14):
    d = c.diff()
    g = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    l = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + g / l.replace(0, np.nan))


def make_trend_gate(bench: pd.Series, stop_atr=2.0, tgt_atr=3.0):
    """Vectorised version of the research engine's TECHNICAL BUY gate (no news/fundamentals - those cannot be
    backtested): weekly trend up, daily trend up, momentum ok (MACD hist>0, RSI<75), beats benchmark over 3-6m,
    not extended (<4 ATR over 50-day). Fresh signal only. Stop 2 ATR, target 3 ATR, 20-bar horizon."""
    def fn(df):
        c = df["close"]
        a = atr(df)
        wk = df.resample("W-FRI").agg({"close": "last"}).dropna()
        wma = wk.close.rolling(30).mean()
        w_up = ((wk.close > wma) & (wma > wma.shift(4))).shift(1)           # known from the previous week's close
        w_up = w_up.reindex(df.index, method="ffill").fillna(False).astype(bool)
        d_up = c > c.rolling(200).mean()
        macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
        hist = macd - macd.ewm(span=9, adjust=False).mean()
        mom = (hist > 0) & (_rsi(c) < 75)
        b = bench.reindex(df.index, method="ffill")
        rs = ((c / c.shift(63) - b / b.shift(63)) + (c / c.shift(126) - b / b.shift(126))) / 2
        ext = (c - c.rolling(50).mean()) / a <= 4
        gate = w_up & d_up & mom & (rs > 0) & ext
        fresh = gate & ~gate.shift(1, fill_value=False)
        return pd.DataFrame({"side": 1, "stop": c - stop_atr * a, "target": c + tgt_atr * a})[fresh]
    return fn


def random_long_2_3(df, every=10):
    """Matched baseline for the trend gate: random long entries with the same 2 ATR stop / 3 ATR target."""
    a = atr(df)
    c = df["close"]
    m = pd.Series(np.arange(len(df)) % every == 0, index=df.index)
    return pd.DataFrame({"side": 1, "stop": c - 2 * a, "target": c + 3 * a})[m]


def random_weekly(df, every=65):
    """Matched baseline for weekly_200ma_touch: random long entry every ~13 weeks, same 20% stop, no target, same hold."""
    c = df["close"]
    m = pd.Series(np.arange(len(df)) % every == 0, index=df.index)
    return pd.DataFrame({"side": 1, "stop": c * 0.8, "target": np.nan})[m]


def random_long(df, every=10, rr=RR):
    a = atr(df)
    m = pd.Series(np.arange(len(df)) % every == 0, index=df.index)
    return _frame(m, 1, df.close - 1.5 * a, df.close, rr)


# ---------------------------------------------------------------- intraday (5m)
def _session_levels(df):
    d = df.index.normalize()
    daily = df.groupby(d).agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
    prev = daily.shift()
    return prev.reindex(d).set_index(df.index)


def _vwap(df):
    d = df.index.normalize()
    tp = (df.high + df.low + df.close) / 3
    v = df.volume.replace(0, np.nan).fillna(1)
    return (tp * v).groupby(d).cumsum() / v.groupby(d).cumsum()


def intraday_pdl_sweep(df, use_vwap=False, first_minutes=90, rr=RR):
    """5m: first 90 min, sweep previous-day low/high, candle closes back inside -> reversal.
    Optional VWAP side filter (T04vDiuAG4w). Skip first candle (iTWMIaqYLJg)."""
    lv = _session_levels(df)
    t = df.index
    mins = (t.hour * 60 + t.minute) - (t.normalize().hour * 60)
    open_min = df.groupby(t.normalize()).apply(lambda g: g.index[0].hour * 60 + g.index[0].minute)
    start = pd.Series(t.normalize(), index=t).map(open_min)
    since_open = (t.hour * 60 + t.minute) - start.to_numpy()
    window = (since_open >= 5) & (since_open <= first_minutes)
    swept_lo = df.low.groupby(t.normalize()).cummin() < lv.low
    swept_hi = df.high.groupby(t.normalize()).cummax() > lv.high
    day_lo = df.low.groupby(t.normalize()).cummin()
    day_hi = df.high.groupby(t.normalize()).cummax()
    long_m = window & swept_lo & (df.close > lv.low) & (df.close > df.open) & (df.close.shift() <= lv.low)
    short_m = window & swept_hi & (df.close < lv.high) & (df.close < df.open) & (df.close.shift() >= lv.high)
    if use_vwap:
        vw = _vwap(df)
        long_m &= df.close > vw
        short_m &= df.close < vw
    buf_l = (day_lo * 0.0005)
    return _both(_frame(long_m, 1, day_lo - buf_l, df.close, rr), _frame(short_m, -1, day_hi + buf_l, df.close, rr))


def intraday_random(df, every=12, rr=RR):
    t = df.index
    m = pd.Series(np.arange(len(df)) % every == 0, index=t)
    a = atr(df)
    up = df.close > _vwap(df)
    return _both(_frame(m & up, 1, df.close - 1.5 * a, df.close, rr), _frame(m & ~up, -1, df.close + 1.5 * a, df.close, rr))


META = {
    "pdl_sweep_reversal": {
        "title": "Previous-day high/low liquidity sweep",
        "rule": "Price takes out yesterday's low (high), then closes back above (below) it with a rejection candle. "
                "Stop just beyond the sweep extreme, target 2R.",
        "sources": ["iTWMIaqYLJg", "rWBH5R8myU4", "IOBoaM71MUA", "UjAUyTUgG-I", "vQ33R1JwjFs", "qx16jIz1qjo"]},
    "equal_lows_sweep": {
        "title": "Obvious level stop-hunt (3+ equal lows/highs)",
        "rule": "A level touched 3+ times is where retail stops sit. Enter only after price sweeps it and closes back inside. "
                "Stop beyond the sweep, target 2R.",
        "sources": ["-0LWyewSWzw", "mb0AeY9YyPg", "IOBoaM71MUA"]},
    "zone_wick_rejection": {
        "title": "Turning-point zone + long-wick rejection",
        "rule": "Zone built from 3+ swing turning points; on the next touch take the long-wick rejection candle "
                "(wick >= 2x body). Stop beyond the wick, target 2R.",
        "sources": ["mb0AeY9YyPg"]},
    "fib_golden_zone": {
        "title": "Fibonacci golden zone (50-61.8%) pullback",
        "rule": "In trend, wait for a pullback into 50-61.8% of the last impulse and a confirmation candle. "
                "Stop below 78.6%, target the swing extreme.",
        "sources": ["3gj7MbZ0vHs", "6npzNWbL9CY", "37uPX6Li-xE"]},
    "breakout_retest": {
        "title": "Breakout, then retest (no direct breakout)",
        "rule": "After a 20-bar breakout, buy only when price retests the broken level and holds. Stop below retest low, target 2R.",
        "sources": ["T04vDiuAG4w", "UjAUyTUgG-I", "YEmDA434atA", "37uPX6Li-xE"]},
    "direct_breakout": {
        "title": "Direct breakout (control)",
        "rule": "Buy the breakout candle itself. Videos say not to; kept to test that advice.",
        "sources": []},
    "weekly_200ma_touch": {
        "title": "Weekly 200-MA touch (long term)",
        "rule": "Weekly candle touches the 200-week moving average and closes above: long-term buy, hold up to a year.",
        "sources": ["03vmP-pS7AY", "kbYrqnsQK2E"]},
    "intraday_pdl_sweep": {
        "title": "Intraday PDH/PDL sweep (first 90 min, 5m)",
        "rule": "Skip the first candle. In the first 90 min, sweep of previous-day low/high and a 5m close back inside. "
                "Stop beyond the day extreme, target 2R, exit by session end.",
        "sources": ["iTWMIaqYLJg", "rWBH5R8myU4", "qx16jIz1qjo"]},
    "intraday_pdl_sweep_vwap": {
        "title": "Intraday PDH/PDL sweep + VWAP side filter",
        "rule": "Same as intraday sweep, but longs only above VWAP and shorts only below VWAP.",
        "sources": ["T04vDiuAG4w", "iTWMIaqYLJg"]},
}

DAILY = {
    "random_baseline": random_baseline,
    "random_long": random_long,
    "pdl_sweep_reversal": pdl_sweep_reversal,
    "equal_lows_sweep": equal_lows_sweep,
    "zone_wick_rejection": zone_wick_rejection,
    "fib_golden_zone": fib_golden_zone,
    "breakout_retest": breakout_retest,
    "direct_breakout": direct_breakout,
}

INTRADAY = {
    "intraday_random": intraday_random,
    "intraday_pdl_sweep": intraday_pdl_sweep,
    "intraday_pdl_sweep_vwap": lambda df: intraday_pdl_sweep(df, use_vwap=True),
}
