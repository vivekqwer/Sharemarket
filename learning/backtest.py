"""Generic event backtester for rule-based strategies on OHLCV data.

A strategy is a function  f(df) -> DataFrame[signal rows]  with columns:
    side   : +1 long / -1 short
    stop   : stop-loss price
    target : take-profit price (NaN = none, exit on time)
indexed by the bar on which the signal is known (bar close). Entry happens at the NEXT bar's open
(no look-ahead). If stop and target are both touched in one bar, the stop is assumed first (conservative).

Intraday mode closes every trade at the last bar of its session.
"""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DAILY = ROOT / "data" / "prices" / "daily"
INTRADAY = ROOT / "data" / "prices" / "intraday"


@dataclass
class Result:
    name: str
    trades: int
    win_rate: float
    avg_r: float
    expectancy_pct: float
    profit_factor: float
    max_dd_r: float
    avg_bars: float

    def row(self) -> dict:
        return self.__dict__


def simulate(df: pd.DataFrame, sig: pd.DataFrame, max_bars: int = 20, intraday: bool = False,
             cost_pct: float = 0.05) -> pd.DataFrame:
    """Return one row per trade. cost_pct = round-trip cost in % of price (brokerage+slippage)."""
    if sig is None or sig.empty:
        return pd.DataFrame()
    o, h, l, c = (df[k].to_numpy() for k in ("open", "high", "low", "close"))
    idx = df.index
    pos = {t: i for i, t in enumerate(idx)}
    day = idx.normalize() if intraday else None
    trades, busy_until = [], -1
    for t, s in sig.iterrows():
        i = pos.get(t)
        if i is None or i + 1 >= len(df) or i < busy_until:
            continue                                   # one position at a time per instrument
        e_i = i + 1
        if intraday and day[e_i] != day[i]:
            continue                                   # never carry a signal into the next session
        entry, side, stop, tgt = o[e_i], s["side"], s["stop"], s.get("target", np.nan)
        risk = (entry - stop) * side
        # skip degenerate trades: stop already passed at entry, or risk < 0.2% of price (flat/bad data)
        if not np.isfinite(risk) or risk <= entry * 0.002:
            continue
        exit_p, exit_i, why = None, None, "time"
        last = min(len(df) - 1, e_i + max_bars - 1)
        for j in range(e_i, last + 1):
            if intraday and day[j] != day[e_i]:
                exit_p, exit_i, why = c[j - 1], j - 1, "eod"
                break
            hit_stop = l[j] <= stop if side > 0 else h[j] >= stop
            hit_tgt = np.isfinite(tgt) and (h[j] >= tgt if side > 0 else l[j] <= tgt)
            if hit_stop:
                exit_p, exit_i, why = stop, j, "stop"
                break
            if hit_tgt:
                exit_p, exit_i, why = tgt, j, "target"
                break
        if exit_p is None:
            exit_p, exit_i = c[last], last
        gross = (exit_p - entry) * side
        net = gross - entry * cost_pct / 100
        trades.append({"time": idx[e_i], "side": side, "entry": entry, "exit": exit_p, "why": why,
                       "r": net / risk, "ret_pct": net / entry * 100, "bars": exit_i - e_i + 1})
        busy_until = exit_i + 1
    return pd.DataFrame(trades)


def summarize(name: str, trades: pd.DataFrame) -> Result:
    if trades.empty:
        return Result(name, 0, np.nan, np.nan, np.nan, np.nan, np.nan, np.nan)
    r = trades["r"]
    wins, losses = r[r > 0].sum(), -r[r < 0].sum()
    eq = r.cumsum()
    return Result(
        name=name, trades=len(trades), win_rate=round((r > 0).mean() * 100, 1),
        avg_r=round(r.mean(), 3), expectancy_pct=round(trades["ret_pct"].mean(), 3),
        profit_factor=round(wins / losses, 2) if losses else np.inf,
        max_dd_r=round((eq.cummax() - eq).max(), 1), avg_bars=round(trades["bars"].mean(), 1),
    )


def load_daily(universe: str, tickers: list[str] | None = None, min_rows: int = 300):
    for f in sorted((DAILY / universe).glob("*.parquet")):
        if tickers and f.stem not in tickers:
            continue
        df = pd.read_parquet(f).dropna(subset=["open", "high", "low", "close"])
        df = df[(df["high"] >= df["low"]) & (df["close"] > 0)]
        if len(df) >= min_rows:
            yield f.stem, df


def load_intraday(interval: str, universe: str):
    for f in sorted((INTRADAY / interval / universe).glob("*.parquet")):
        df = pd.read_parquet(f).dropna(subset=["open", "high", "low", "close"])
        if df.index.tz is not None:
            df.index = df.index.tz_convert("Asia/Kolkata" if universe != "sti" else "Asia/Singapore").tz_localize(None)
        if len(df) > 100:
            yield f.stem, df


def run_strategy(name: str, fn, data, max_bars=20, intraday=False, since: str | None = None) -> tuple[Result, pd.DataFrame]:
    all_trades = []
    for ticker, df in data:
        if since:
            df = df[df.index >= since]
        try:
            sig = fn(df)
            tr = simulate(df, sig, max_bars=max_bars, intraday=intraday)
        except Exception:
            continue
        if not tr.empty:
            tr["ticker"] = ticker
            all_trades.append(tr)
    trades = pd.concat(all_trades, ignore_index=True) if all_trades else pd.DataFrame()
    return summarize(name, trades), trades
