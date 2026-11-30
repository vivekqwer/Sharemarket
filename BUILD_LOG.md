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

## 2026-11-29 — Phase 3: Learning from YouTube (in progress)
**Done**
- 4th channel added: @gautammjhaa (247 videos). Total 3522 videos, ~881 h. Strategy-titled (priority) = 739 videos, ~119 h
  (405 Shorts ≈ 0.4 h, 210 mid 3–20 min ≈ 42 h, 124 long >20 min ≈ 83 h).
- 31 transcripts → 4 parallel extraction agents → `knowledge/strategies.md`, `principles.md`, `index.json`
  (110 strategy rules, 85 testable). Two Shorts watched via frames + audio, extracted by hand (`visual__*.json`).
- `learning/visual.py` (download, scene/periodic frames, contact sheets, local Whisper, storyboard),
  `learning/video_pipeline.py` (`--priority --tier N --no-audio`, channels interleaved, resumable, status in `_status.jsonl`).
- `learning/backtest.py` (next-bar-open entries, stop-first, 0.05% cost, degenerate-trade guard), `strategies.py` (8 families + baselines),
  `run_backtests.py` → `knowledge/backtests.md`.
- Backend `/api/knowledge/*` + dashboard **Knowledge** tab (Coverage, Strategies+backtests, Principles, Videos). Verified in browser.
  Verdict compares to the BEST random baseline of the same market (a first version overstated edges; fixed).
- Fixed: backtest R explosion on flat data; intraday "indices" row mixed US/IST sessions (now Indian indices only).

**Backtest findings (honest)**
- Daily NSE/US/SGX: pdl sweep, equal-lows sweep, zone wick rejection, fib golden zone, breakout-retest all ≈ random (avg R −0.08…+0.08). No edge.
- Weekly 200-MA touch beats matched random entries: NSE 1.337 vs 0.944 R, US 0.916 vs 0.586 R (+0.33–0.39R). Caveats: survivorship bias,
  signals clustered in few market episodes, negative in 2018–19 on NSE. Treat as "watch", not BUY.
- Intraday: 60 days of 5m only. Nifty50 stocks no edge (−0.055 vs −0.088). Indian indices PDL sweep 54% win but n=63 → inconclusive.

**Limits discovered**
- Local Whisper `small` on i3-7100U: >10 min for a 71 s clip, and Hindi output with music is poor. Not viable beyond a few clips.
- YouTube captions: IP blocks after ~30 requests; only ~45/3522 transcripts so far. Needs new IP/proxy for speed.
- Coverage tab shows the real numbers (audio 1%, video watched <1% at this point).

**Pending**
- Frames for 405 priority Shorts running (~20–40 s each); captions fetcher running with cooldowns.
- Interpret processed Shorts (Claude views contact sheets via subagents) → extend knowledge → re-backtest.
- Daily scheduler for 5m data so intraday evidence accumulates (needs user OK).
- Nothing from video strategies is wired into live signals yet (none passed).

## 2026-11-29 — Phase 4: Research engine + always-on workers (knowledge-first)
**Done**
- `research/`: technical (multi-timeframe, S/R, ATR risk plan), regime (index + VIX), news (90-day Google News + Yahoo,
  finance lexicon, red-flag regex, dedupe), fundamentals (yfinance, 7-day cache), learned (only backtest-proven video
  strategies), engine (gated BUY/WATCH/HOLD/EXIT/AVOID with checks + blockers), ledger (forward-test track record),
  batch (screen ~1000 stocks, research top N with helper threads). Tested on RELIANCE, TCS, AAPL, D05.SI.
- `backend/app/research_api.py`: /api/research/picks, /stock/{t}, /track-record, /api/system/workers.
- `workers/supervisor.py` + `install_startup_task.ps1`: Windows logon task "TradeSignalWorkers" (user-level, hidden).
  Keeps web dashboard (127.0.0.1:8000), slow YouTube captions, Shorts frames (100/day cap, mobile data) alive; runs news
  (20 min), prices (12 h), signals, research batch (6 h), intraday (24 h), ledger (1 h), backtests (weekly).
  Remove: `Unregister-ScheduledTask -TaskName TradeSignalWorkers -Confirm:$false`.
- Caption fetcher: ~1 request/min, cooldown 60→180 min, resumes instantly on public-IP change.
- Mobile hotspot test: laptop already uses Airtel mobile (shared IPv4); IPv6 also blocked. User chose slow + steady.
- `learning/interpret_queue.py`: ready = audio (+ frames for Shorts). 15 more videos learned by 3 helper agents
  (3 long via captions, 12 Shorts via captions + frames synced). Knowledge: 48 videos, 135 rules (102 testable).
- Fixes: supervisor matched other projects' processes (now exact Sharemarket paths, python-only, cheap scan).

**Findings**
- PC overloaded by other projects (clipstudio_worker.py ~160% CPU, social-media tests); RAM ~87%. Everything here is slow.
- Coverage: 47 / 3522 videos learned (1.3%). Rest waits on captions (IP block) – expected days/weeks at slow pace.
- Understanding videos needs Claude (this session's helper agents). Fully automatic understanding needs a Claude API key (ROADMAP).

**Pending (user order: knowledge first, dashboard after)**
- Keep learning batches as audio arrives; Picks/Research/Track-record UI pages; ROADMAP.md + Dockerfile; gate backtest re-run.

## 2026-11-29 — Phase 5: Zero-cost learning at scale
**Done**
- Paid Claude API built then disabled at the user's request (key removed, cap $0, $0 spent). `learning/auto_learn.py`
  (Batch API, budget cap) kept for the future.
- Free path: helper agents inside the Claude Code session (user's plan, no extra $). Shorts whose audio is blocked are
  learned from frames now (`method: frames only (audio pending)`, `audio_pending: true`) and re-learned when audio arrives.
- `interpret_queue.py` writes `visual_only.json`; rounds of 6 videos per agent in `data/knowledge/rounds/`.
- Round 1-2: 18 agents, 107 Shorts. Round 3: 13 Shorts (running).
- Knowledge now: 155 videos learned (boomingbulls 62, gautammjhaa 32, learner_gautammm 30, thetraderoomsss 30),
  216 rules (154 testable). Usefulness: 52 videos >= 3, 48 videos with no real content (promo/face-cam).

**Findings**
- Local Whisper at below-normal priority is starved by the user's other projects (CPU 100%): ~0 Shorts/hour.
- Startup task returns result 15 when restarted right after `--stop`; at a fresh logon it starts fine. Manual start:
  `Start-Process .venv\Scripts\pythonw.exe workers\supervisor.py -WindowStyle Hidden`.

**Run**: `cd frontend; npm run build` then `.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --port 8000` → http://localhost:8000

**Pending / known gaps**
- Signals use end-of-day delayed data; no live ticks until broker API.
- No scheduler (daily prices/news/signals refresh) yet.
- No payment/subscription integration yet (plan field exists).

- BSE-only stocks not covered (NSE overlap used).
- Live tick data needs broker API (Angel One free / Zerodha ₹500) — deferred by user.
- No scheduler yet for daily news/intraday refresh.

## 2026-11-29 late — learning progress
- Rounds up to 151 + upgrades up to 22 merged: 781/3522 videos learned (boomingbulls 610, gautammjhaa 59, learner_gautammm 37, thetraderoomsss 75); 478 rules, 304 testable.
- Session restart mid-batch: unfinished rounds trimmed to missing videos and relaunched (no duplicates).
- Notable new testable rules: 9/15 EMA steep cross (NIFTY 5m), NIFTY+BANKNIFTY same-candle level break after 10:00, flag/ascending-triangle 5m breakouts, liquidity sweep below equal lows, Type-2 range FVG retest, third-touch level entry.
- System ideas collected: daily max-loss kill switch, news-calendar filter + news-bar slippage, STT hike (fut 0.05%, opt 0.15%), NSE 3:30 closing auction / F&O till 3:40.

## 2026-11-30 — learning progress + cookies support
- 1,019/3,522 videos learned (boomingbulls 848, gautammjhaa 59, learner_gautammm 37, thetraderoomsss 75); 577 rules, 346 testable. Rounds up to 201 merged.
- Workers started from a Claude session were found SUSPENDED after that session ended; restarted via scheduled task `TradeSignalWorkers`.
- YouTube bot-block ("Sign in to confirm you're not a bot") now hits most frame downloads. `--cookies-from-browser edge` fails (DPAPI / app-bound encryption).
- learning/visual.py: uses `youtube_cookies.txt` (project root, gitignored) for video + audio downloads when the file exists. Waiting on the user to export it from Edge.

## 2026-11-30 — backtested the newly-learned patterns (honest verdict)
Coded 8 new families from rounds 60-202 into learning/strategies.py: engulfing, engulfing_trend, pin_bar,
pin_bar_trend, star3 (morning/evening star), fvg_retest, fake_breakout, inside_bar_breakout. Tested vs random_baseline
on NSE Nifty500 (473), US S&P500 (499), SGX STI (30), daily since 2015, entry next-open, 0.05% cost, 20-bar horizon.
Result: on the two large samples (NSE + US) NONE beat random (edges -0.07..+0.02, avg R ~0). SGX showed +0.04..+0.09
"wins" but only 30 tickers and contradicted by NSE+US -> treated as noise, NOT wired into signals.
Confirms: candlestick/FVG/trap/inside-bar = no predictive edge at scale. Robust edges remain weekly_200ma_touch and
(tentatively, small sample) intraday index PDL/PDH sweep. The channels' value is risk/discipline, not entry prediction.
