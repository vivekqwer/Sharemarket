# Sharemarket — Signal Platform

Phase 1: free data acquisition pipeline (no paid APIs).

## Setup
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run (from `data_pipeline/`)
| Command | Does |
|---|---|
| `python symbols.py` | NSE equities, Nifty 50/500, S&P 500, STI, indices → `data/symbols/*.csv` |
| `python prices.py daily` | Full daily OHLCV history (Yahoo) → `data/prices/daily/<universe>/<ticker>.parquet` |
| `python prices.py intraday` | 1m (7d), 5m (60d), 1h (730d) for indices, Nifty 50, STI → `data/prices/intraday/` |
| `python news.py` | 16 RSS feeds (IN/US/SG) → `data/news.db` (SQLite) |
| `python youtube.py` | Video list + transcripts of 3 channels → `data/youtube/<channel>/` (resumable) |

## Limits
- Yahoo data is delayed (~15 min) — fine for history/backtests, not for live signals.
- 1m intraday is kept by Yahoo for 7 days only → run `prices.py intraday` daily to build history.
- YouTube may rate-limit; rerun `youtube.py` to resume.
- `data/` and `logs/` are not committed.
