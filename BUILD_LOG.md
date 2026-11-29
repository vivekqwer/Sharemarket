# Build Log

## 2026-11-29 — Phase 1: Free data acquisition pipeline
**Done**
- Python 3.13 venv + deps (`requirements.txt`).
- `data_pipeline/symbols.py`: NSE 2604, Nifty50 50, Nifty500 501, S&P500 503, STI 30 (hardcoded, verify quarterly), 14 indices/macro.
- `data_pipeline/prices.py`: Yahoo daily max history + intraday 1m/5m/1h, per-ticker parquet, incremental merge, failed list in `_failed.txt`.
- `data_pipeline/news.py`: 16 RSS feeds → SQLite. First runs: 703 articles. Yahoo rssindex 404 → switched to feeds.finance.yahoo.com headline feed.
- `data_pipeline/youtube.py`: yt-dlp channel listing (videos/streams/shorts) + youtube-transcript-api (hi/en), resumable, stops on 5 consecutive errors.
- boomingbulls: 3012 videos listed.

## 2026-11-29 — Phase 2: Dashboard MVP
**Done**
- Price download complete: NSE 2603/2604, S&P 500 503, STI 30, 14 indices; intraday 1m/5m/1h for indices, Nifty 50, STI.
- `data_pipeline/signals.py`: RSI, MACD, SMA 20/50/200, Bollinger, ATR, volume ratio → score -100..100,
  BUY/SELL/HOLD, ATR stop-loss (1.5x) / target (3x), 10-day historical hit rate over ~3 years. 2762 tickers.
- `backend/` FastAPI: JWT auth (bcrypt), register/login/me, overview, signals (filter/sort/paginate),
  stock detail (candles + SMA + RSI + related news), news, watchlist, admin users (plan/enable), data status.
  Admin role granted by `ADMIN_EMAILS` in `.env` (gitignored). Serves built frontend.
- `frontend/` React 18 + Vite + lightweight-charts 4.2: Login, Register, Dashboard, Signals, Stock, News,
  Watchlist, Admin. Dark theme, mobile sidebar.
- Verified in browser: register → dashboard, stock chart, signals filter. API smoke test passed.
- YouTube: IP-blocked after 31 transcripts. Fetcher now waits 30-min cooldowns, 8–15 s per video,
  strategy-titled long videos first. See `LEARNING_PLAN.md`.

- Chrome cookie auto-read fails on Windows (DB locked while Chrome runs + app-bound encryption).
  Fetcher now loads `youtube_cookies.txt` (Netscape export, gitignored) for transcripts and listing.

- User skipped cookie export. Tested: yt-dlp subtitles also 429 (same timedtext server); local Whisper
  not viable (i3-7100U, 8 GB, no GPU). Fetcher now uses adaptive `Pacer`: 20 s base delay, ×1.5 after each
  block, cooldown 30→120 min, retries the same video, never stops. Block lifts after ~30–60 min.

**Run**: `cd frontend; npm run build` then `.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --port 8000` → http://localhost:8000

**Pending / known gaps**
- Signals use end-of-day delayed data; no live ticks until broker API.
- No scheduler (daily prices/news/signals refresh) yet.
- No payment/subscription integration yet (plan field exists).

- BSE-only stocks not covered (NSE overlap used).
- Live tick data needs broker API (Angel One free / Zerodha ₹500) — deferred by user.
- No scheduler yet for daily news/intraday refresh.
