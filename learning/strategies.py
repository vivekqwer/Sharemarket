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


# ---------------------------------------------------------------- candlestick & structure families (learned rounds 60-202)
def _parts(df):
    """body, abs body, range, upper wick, lower wick."""
    body = df.close - df.open
    ab = body.abs()
    rng = (df.high - df.low).replace(0, np.nan)
    uw = df.high - df[["open", "close"]].max(axis=1)
    lw = df[["open", "close"]].min(axis=1) - df.low
    return body, ab, rng, uw, lw


def _pullback_up(df):
    """In a longer uptrend (close>200MA) but pulled back below the 20MA: where reversal LONGS are taught to work."""
    return (df.close > df.close.rolling(200).mean()) & (df.close < df.close.rolling(20).mean())


def _pullback_dn(df):
    return (df.close < df.close.rolling(200).mean()) & (df.close > df.close.rolling(20).mean())


def engulfing(df, rr=RR, trend=False):
    """Bullish/bearish engulfing candle. Stop beyond the engulfing bar, target 2R.
    Sources (visual): candlestick pack taught across boomingbulls Shorts (rounds 63-68)."""
    a = atr(df)
    body = df.close - df.open
    pbody = body.shift()
    bull = (pbody < 0) & (body > 0) & (df.close >= df.open.shift()) & (df.open <= df.close.shift())
    bear = (pbody > 0) & (body < 0) & (df.close <= df.open.shift()) & (df.open >= df.close.shift())
    if trend:
        bull &= _pullback_up(df)
        bear &= _pullback_dn(df)
    return _both(_frame(bull, 1, df.low - 0.1 * a, df.close, rr), _frame(bear, -1, df.high + 0.1 * a, df.close, rr))


def pin_bar(df, rr=RR, trend=False):
    """Hammer (long lower wick) long / shooting star (long upper wick) short; wick >= 2x body, small opposite wick."""
    _, ab, rng, uw, lw = _parts(df)
    a = atr(df)
    hammer = (lw >= 2 * ab) & (uw <= 0.4 * lw) & (rng > 0.5 * a)
    star = (uw >= 2 * ab) & (lw <= 0.4 * uw) & (rng > 0.5 * a)
    if trend:
        hammer &= _pullback_up(df)
        star &= _pullback_dn(df)
    return _both(_frame(hammer, 1, df.low - 0.1 * a, df.close, rr), _frame(star, -1, df.high + 0.1 * a, df.close, rr))


def star3(df, rr=RR):
    """Morning star (3-bar bullish) / evening star (bearish): big bar, small star, strong close past bar-1 midpoint."""
    a = atr(df)
    b = df.close - df.open
    ab = b.abs()
    big1 = ab.shift(2) > 0.6 * a
    small2 = ab.shift(1) < 0.4 * a
    mid1 = (df.open.shift(2) + df.close.shift(2)) / 2
    morning = big1 & small2 & (b.shift(2) < 0) & (b > 0) & (df.close > mid1)
    evening = big1 & small2 & (b.shift(2) > 0) & (b < 0) & (df.close < mid1)
    lo2 = df[["low"]].join(df[["low"]].shift(1), rsuffix="1").min(axis=1)
    hi2 = df[["high"]].join(df[["high"]].shift(1), rsuffix="1").max(axis=1)
    return _both(_frame(morning, 1, lo2 - 0.1 * a, df.close, rr), _frame(evening, -1, hi2 + 0.1 * a, df.close, rr))


def fvg_retest(df, wait=15, rr=RR):
    """Fair value gap: a 3-bar gap (bar1 high < bar3 low = bullish). Enter when price later retraces into the
    gap and closes back in trend direction. Stop beyond the far edge, target 2R. Sources: FVG/IFVG Shorts."""
    a = atr(df)
    bull_gap = df.low > df.high.shift(2)                  # bullish FVG confirmed at this bar
    bear_gap = df.high < df.low.shift(2)
    gtop = df.low.where(bull_gap).ffill(limit=wait)       # gap zone = [high[-2], low] carried forward
    gbot = df.high.shift(2).where(bull_gap).ffill(limit=wait)
    long_m = ~bull_gap & (df.low <= gtop) & (df.close >= gbot) & (df.close > df.open)
    sbot = df.high.where(bear_gap).ffill(limit=wait)
    stop_zone = df.low.shift(2).where(bear_gap).ffill(limit=wait)
    short_m = ~bear_gap & (df.high >= sbot) & (df.close <= stop_zone) & (df.close < df.open)
    return _both(_frame(long_m, 1, gbot - 0.1 * a, df.close, rr), _frame(short_m, -1, stop_zone + 0.1 * a, df.close, rr))


def fake_breakout(df, look=20, rr=RR):
    """Bull trap: price breaks the N-bar high but closes back below it -> short. Mirror bear trap -> long.
    Sources: 'don't trust direct breakouts', bull-trap Shorts (rounds 68, 96, 169)."""
    a = atr(df)
    hh = df.high.rolling(look).max().shift()
    ll = df.low.rolling(look).min().shift()
    short_m = (df.high > hh) & (df.close < hh) & (df.close < df.open)
    long_m = (df.low < ll) & (df.close > ll) & (df.close > df.open)
    return _both(_frame(long_m, 1, df.low - 0.1 * a, df.close, rr), _frame(short_m, -1, df.high + 0.1 * a, df.close, rr))


def inside_bar_breakout(df, rr=RR):
    """Inside bar (range within the prior bar), then a close beyond the mother bar -> go with the break."""
    a = atr(df)
    inside = (df.high.shift() <= df.high.shift(2)) & (df.low.shift() >= df.low.shift(2))   # bar-1 inside bar-2
    long_m = inside & (df.close > df.high.shift(2))
    short_m = inside & (df.close < df.low.shift(2))
    return _both(_frame(long_m, 1, df.low.shift(2) - 0.1 * a, df.close, rr),
                 _frame(short_m, -1, df.high.shift(2) + 0.1 * a, df.close, rr))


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
    "engulfing": {
        "title": "Engulfing candle (anywhere)",
        "rule": "Bullish/bearish engulfing bar. Stop beyond the engulfing bar, target 2R.",
        "sources": ["candlestick pack (rounds 63-68)"]},
    "engulfing_trend": {
        "title": "Engulfing at a pullback in trend",
        "rule": "Engulfing bar only when price is pulled back (below 20MA) inside a longer trend (200MA): the channels say "
                "patterns only work at a level in a trend, not anywhere.",
        "sources": ["candlestick pack + 'pattern needs context'"]},
    "pin_bar": {
        "title": "Hammer / shooting-star pin bar",
        "rule": "Long lower wick (hammer) long / long upper wick (shooting star) short; wick >= 2x body. Stop beyond the wick, 2R.",
        "sources": ["candlestick pack"]},
    "pin_bar_trend": {
        "title": "Pin bar at a pullback in trend",
        "rule": "Hammer/shooting star only on a pullback inside a longer trend.",
        "sources": ["candlestick pack + context"]},
    "star3": {
        "title": "Morning / evening star (3 bar)",
        "rule": "Big bar, small star, strong reversal bar closing past the first bar's midpoint. Stop beyond the 2-bar extreme, 2R.",
        "sources": ["candlestick pack (Morning/Evening Star Shorts)"]},
    "fvg_retest": {
        "title": "Fair value gap retest",
        "rule": "A 3-bar gap (bar-1 high < bar-3 low = bullish). Enter when price later retraces into the gap and closes "
                "back in the gap's direction. Stop beyond the far edge, 2R.",
        "sources": ["FVG / IFVG Shorts (rounds 117-191)"]},
    "fake_breakout": {
        "title": "Fake breakout / trap (fade the failed break)",
        "rule": "Price breaks the 20-bar high but closes back below it -> short (bull trap). Mirror bear trap -> long.",
        "sources": ["'don't trust direct breakouts', bull-trap Shorts (rounds 68, 96, 169)"]},
    "inside_bar_breakout": {
        "title": "Inside-bar breakout",
        "rule": "Inside bar (range within the prior bar), then a close beyond the mother bar -> trade the break.",
        "sources": ["inside-candle breakout (round 149)"]},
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
    "engulfing": engulfing,
    "engulfing_trend": lambda df: engulfing(df, trend=True),
    "pin_bar": pin_bar,
    "pin_bar_trend": lambda df: pin_bar(df, trend=True),
    "star3": star3,
    "fvg_retest": fvg_retest,
    "fake_breakout": fake_breakout,
    "inside_bar_breakout": inside_bar_breakout,
}

INTRADAY = {
    "intraday_random": intraday_random,
    "intraday_pdl_sweep": intraday_pdl_sweep,
    "intraday_pdl_sweep_vwap": lambda df: intraday_pdl_sweep(df, use_vwap=True),
}
