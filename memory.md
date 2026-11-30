# Sharemarket Project — Memory

## Goal (user request, 2026-11-29)
- SaaS platform: stock buy/sell signals, news, alerts, multi-user registration, sellable.
- Markets: NSE, BSE, US, Singapore.
- Learn strategies from 3 YouTube channels (links pending).

## Reality constraints (told to user)
- 100% accurate prediction impossible; target = probability signals + backtested win-rate.
- Microsecond data = HFT/colocation only. Retail broker websockets ~ms–1s ticks. Free public data (Yahoo) = ~15 min delayed.
- Claude cannot watch videos; can extract transcripts and derive strategies.
- Selling stock tips in India needs SEBI Research Analyst (RA) registration. Redistributing live NSE data to paying users needs exchange data license.

## Proposed stack (default, not confirmed)
- Frontend: Next.js dashboard. Backend: Python FastAPI. DB: PostgreSQL + TimescaleDB. Cache/pubsub: Redis.
- India data: Dhan / Angel One SmartAPI (free) or Zerodha Kite Connect (paid).
- US: Alpaca / Polygon. SGX: paid vendor.

## Broker / data cost (FAQ)
- User has Zerodha account.
- Kite Connect: Personal (free) = orders only, no market data. Connect plan ~₹500/month = live websocket + historical data. Verify at developers.kite.trade.
- No trading balance needed for data/API; funds needed only to place trades.
- Free alternative: Angel One SmartAPI (live + historical free, needs Angel account).

## Inputs from user
- Repo: git@github.com:vivekqwer/Sharemarket.git (branch main)
- YouTube channels: @boomingbulls, @learner_gautammm, @thetraderoomsss (in data_pipeline/config.py)
- Decision: paid APIs later; first acquire all free data.

## Admin
- Admin email set in D:\Sharemarket\.env (ADMIN_EMAILS, gitignored). First-user-admin rule removed.

## YouTube learning (FAQ)
- 3275 videos, ~871 h. ~675 strategy-titled. No GPU → local Whisper not practical.
- Transcript API IP-blocks fast; fetcher uses cooldowns. Plan in LEARNING_PLAN.md.
- Cookies route abandoned (user didn't want to export). Fetcher still auto-uses D:\Sharemarket\youtube_cookies.txt if ever present.
- Current route: adaptive slow fetch (Pacer in youtube.py). yt-dlp subs also 429. No Whisper (weak CPU).
- Faster options if needed: mobile hotspot (new IP, free) or paid rotating proxy (youtube-transcript-api supports Webshare).
- User wants thorough learning from all videos and improvements applied to the system.

## Learning pipeline (FAQ)
- 4 channels: @boomingbulls, @learner_gautammm, @thetraderoomsss, @gautammjhaa. 3522 videos, ~881 h; 739 priority (strategy-titled), 119 h.
- User chose "priority videos first". User wants video+audio synced learning, "no mistakes"; be honest about coverage.
- Tools: learning/visual.py, video_pipeline.py, backtest.py, strategies.py, run_backtests.py, merge.py. Knowledge output in knowledge/ (committed); raw in data/knowledge (ignored).
- Whisper local too slow (i3, 8 GB); captions IP-blocked. Frames-only for Shorts works (~20–40 s each).
- Backtest result: only weekly 200-MA touch beats matched random; daily/intraday video strategies show no edge so far. Don't wire unproven strategies into signals.
- Test account for local browser checks: devtest@example.com (users.db deleted after; never the user's real email).

## Always-on workers (FAQ)
- Logon task "TradeSignalWorkers" runs workers/supervisor.py (pythonw). Status: data/workers/status.json, log: logs/workers.log.
- Stop: `.venv\Scripts\python.exe workers\supervisor.py --stop` (children keep running). venv python shows 2 processes (launcher+child) – not duplicates.
- Internet is the user's phone (Airtel mobile, shared IPv4) → YouTube blocks often; data is metered → Shorts frames capped 100/day, long videos manual only.
- PC is shared with heavy other projects (clipstudio_worker, social medi engin) → CPU 100%. Don't kill their processes.
- User order (2026-11-29): learn ALL videos first, then build dashboard. Picks/Research UI pages deferred.
- Research engine in research/ (gated verdicts + ledger). Conviction ≠ probability; accuracy judged by ledger.

## Video understanding cost (FAQ)
- User does NOT want to spend money on the Claude API (2026-11-29). Key removed from .env, api_state cap = $0, $0 spent.
  learning/auto_learn.py stays in code but skips without a key. Never re-enable without the user's explicit OK.
- Free path: learn ready videos with helper agents inside a Claude Code session (uses the user's plan, no extra $).
  Audio for Shorts comes from local Whisper (learning/audio_shorts.py, supervisor service).
- Workflow per round: `python learning/interpret_queue.py` -> split visual_only.json / ready.json into
  data/knowledge/rounds/round_NN.json (6 per agent) -> helper agents follow SCHEMA.md -> `python learning/merge.py`.
- User says: use as many tokens as needed, but no extra money.
- USER ORDER (2026-11-29, repeated many times): learn ALL videos of the 4 channels first; only after that start
  dashboard / system work, built from that knowledge. Do not work on dashboard features before that.
- Frames worker: ALL 2,053 Shorts, no daily cap (~1.5 MB each, ~3 GB total on mobile data).
  User then chose: keep 3 Shorts helpers (pause 8 s) + 1 long-video helper (video_long: --priority --tier 2,
  frame every 10 s at 480p, 30 s pause, ~20-60 MB per video). Long videos still lack audio (captions blocked).
- USER ORDER (2026-11-29 23:45): everything learned must become dashboard FUNCTIONALITY, all in one place, implemented
  properly (not just a list). After learning: backtest each testable rule vs matched random, wire only proven ones into
  signals/alerts; risk tools (position sizer, daily kill switch, news/CPI filter, STT costs), knowledge browser per channel.
- BACKTEST FINDING (2026-11-30): coded + tested the newly-learned patterns (engulfing, pin bar, star3, fvg_retest,
  fake_breakout, inside_bar_breakout, + trend-filtered variants) in learning/strategies.py. On NSE(473)+US(499) daily,
  NONE beat random. SGX(30) "wins" are noise (contradicted by the big samples). Only weekly_200ma_touch and intraday
  index sweep hold. => dashboard signals must use ONLY backtest-passing strategies, never raw video patterns.
- USER SPEC (2026-11-30): main screen = type a share name -> system checks ALL parameters + all learned knowledge ->
  tells in real time WHEN to buy / WHEN to sell (entry, stop, targets, reason). Builds on research/engine.py.
- FREEZE FIX (2026-11-30): supervisor + workers kept getting fully SUSPENDED (~hourly, all threads "Suspended",
  status.json stale) even when task-launched — it was Windows power-throttling (EcoQoS) suspending hidden below-normal
  background processes. Fix committed in workers/supervisor.py: `_no_throttle(pid)` calls SetProcessInformation
  (ProcessPowerThrottling, EXECUTION_SPEED off) for the supervisor itself and every child it spawns. If it ever
  freezes again: Stop-Process the Sharemarket worker scripts, then `Start-ScheduledTask TradeSignalWorkers`. Always
  start via the task, not Start-Process from a Claude session.
- Cookies (2026-11-30): user offered Edge. `--cookies-from-browser edge` FAILS ("Failed to decrypt with DPAPI",
  app-bound encryption, yt-dlp issue 10927); no Firefox installed. Route: user exports youtube.com cookies from Edge
  with a cookies.txt extension to D:\Sharemarket\youtube_cookies.txt (gitignored). learning/visual.py and
  data_pipeline/youtube.py both use that file automatically when present. Advise a secondary Google account.
  Do not try player-client spoofing to dodge the bot check.
- 2026-11-29 22:45: YouTube now bot-blocks frame downloads too ("Sign in to confirm you're not a bot", ~60% fail).
  User chose option 2: keep running slowly as-is (no WiFi change, no cookies). 817/3522 learned at that point.
- Caveat: make_rounds.py marks videos as claimed when it writes round files. If a session stops before launching
  helpers, those rounds (e.g. 92-94 on 2026-11-29) must be launched manually — the monitor won't flag them again.
- Caption fetcher order: long videos first (Shorts are covered by frames + Whisper), then Shorts.
- Learning loop in session: Monitor polls interpret_queue every 5 min; at >= 24 frames-only Shorts, launch a round.
- Long videos (1,469, ~880 h) need captions; blocked on this shared Airtel IP. Free fix: run the PC on any other
  network (home/office/college WiFi) for a while; the fetcher resumes instantly on IP change.

## Status
- Phase 1 data pipeline built (see BUILD_LOG.md, README.md). Data in D:\Sharemarket\data (gitignored).
- Phase 2 dashboard MVP built (backend/, frontend/). Run steps in BUILD_LOG.md.
- Next: transcript knowledge extraction → backtest → strategy signals; scheduler; payments.
