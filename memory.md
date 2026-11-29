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

## Status
- Phase 1 data pipeline built (see BUILD_LOG.md, README.md). Data in D:\Sharemarket\data (gitignored).
- Next: strategy extraction from transcripts, backtests, dashboard.
