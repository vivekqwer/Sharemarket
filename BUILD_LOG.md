# Build Log

## 2026-11-29 — Phase 1: Free data acquisition pipeline
**Done**
- Python 3.13 venv + deps (`requirements.txt`).
- `data_pipeline/symbols.py`: NSE 2604, Nifty50 50, Nifty500 501, S&P500 503, STI 30 (hardcoded, verify quarterly), 14 indices/macro.
- `data_pipeline/prices.py`: Yahoo daily max history + intraday 1m/5m/1h, per-ticker parquet, incremental merge, failed list in `_failed.txt`.
- `data_pipeline/news.py`: 16 RSS feeds → SQLite. First runs: 703 articles. Yahoo rssindex 404 → switched to feeds.finance.yahoo.com headline feed.
- `data_pipeline/youtube.py`: yt-dlp channel listing (videos/streams/shorts) + youtube-transcript-api (hi/en), resumable, stops on 5 consecutive errors.
- boomingbulls: 3012 videos listed.

**Pending / known gaps**
- BSE-only stocks not covered (NSE overlap used).
- Live tick data needs broker API (Angel One free / Zerodha ₹500) — deferred by user.
- No scheduler yet for daily news/intraday refresh.
