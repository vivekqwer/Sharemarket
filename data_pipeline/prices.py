"""Download OHLCV price history from Yahoo Finance (free, delayed).

Daily: full history for every symbol universe, one parquet per ticker.
Intraday: Yahoo keeps only 1m=7d, 5m=60d, 1h=730d, so run daily to accumulate.
"""
import sys
import time
import pandas as pd
import yfinance as yf

from config import DAILY_DIR, INTRADAY_DIR, get_logger
import symbols

log = get_logger("prices")

BATCH = 50
INTRADAY = {"1m": "7d", "5m": "60d", "1h": "730d"}


def _safe(t: str) -> str:
    return t.replace("^", "IDX_").replace("=", "_").replace("/", "_")


def _split(df: pd.DataFrame, tickers: list[str]) -> dict[str, pd.DataFrame]:
    res = {}
    if df is None or df.empty:
        return res
    if isinstance(df.columns, pd.MultiIndex):
        for t in tickers:
            if t in df.columns.get_level_values(0):
                sub = df[t].dropna(how="all")
                if not sub.empty:
                    res[t] = sub
    elif len(tickers) == 1:
        res[tickers[0]] = df.dropna(how="all")
    return res


def _merge_save(path, new: pd.DataFrame):
    new = new.copy()
    new.columns = [str(c).lower().replace(" ", "_") for c in new.columns]
    if path.exists():
        old = pd.read_parquet(path)
        new = pd.concat([old, new])
        new = new[~new.index.duplicated(keep="last")]
    new.sort_index().to_parquet(path)


def download(tickers: list[str], interval: str, period: str, out_dir) -> tuple[int, list[str]]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ok, failed = 0, []
    for i in range(0, len(tickers), BATCH):
        batch = tickers[i:i + BATCH]
        try:
            df = yf.download(batch, period=period, interval=interval, group_by="ticker",
                             auto_adjust=False, threads=True, progress=False)
        except Exception as e:  # network / rate limit
            log.warning("batch %d failed: %s; retrying in 30s", i, e)
            time.sleep(30)
            try:
                df = yf.download(batch, period=period, interval=interval, group_by="ticker",
                                 auto_adjust=False, threads=True, progress=False)
            except Exception as e2:
                log.error("batch %d failed again: %s", i, e2)
                failed += batch
                continue
        got = _split(df, batch)
        for t, sub in got.items():
            _merge_save(out_dir / f"{_safe(t)}.parquet", sub)
        ok += len(got)
        failed += [t for t in batch if t not in got]
        log.info("%s %s: %d/%d done", interval, out_dir.name, min(i + BATCH, len(tickers)), len(tickers))
        time.sleep(2)
    return ok, failed


def run_daily(universes=("indices", "nse", "sp500", "sti"), period="max"):
    """period='max' = full history; period='1mo' = incremental refresh (merged into existing parquet)."""
    for u in universes:
        tickers = symbols.load(u)["yahoo"].dropna().unique().tolist()
        ok, failed = download(tickers, "1d", period, DAILY_DIR / u)
        log.info("DAILY %s: ok=%d failed=%d", u, ok, len(failed))
        if failed:
            (DAILY_DIR / u / "_failed.txt").write_text("\n".join(failed))


def run_intraday(universes=("indices", "nifty50", "sti")):
    for u in universes:
        tickers = symbols.load(u)["yahoo"].dropna().unique().tolist()
        for interval, period in INTRADAY.items():
            ok, failed = download(tickers, interval, period, INTRADAY_DIR / interval / u)
            log.info("INTRADAY %s %s: ok=%d failed=%d", interval, u, ok, len(failed))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "daily-inc":
        run_daily(period="1mo")
    if mode in ("daily", "all"):
        run_daily()
    if mode in ("intraday", "all"):
        run_intraday()
