# YouTube Learning Plan

## Source
| Channel | Videos | Streams | Shorts | Strategy-titled | Hours |
|---|---|---|---|---|---|
| @boomingbulls | 1089 | 285 | 1638 | 556 | ~819 |
| @learner_gautammm | 26 | 0 | 94 | 38 | ~4 |
| @thetraderoomsss | 16 | 22 | 105 | 81 | ~48 |

Claude cannot watch video frames. Learning uses transcripts (spoken words, mostly Hindi auto-captions).
Charts drawn on screen are lost unless the speaker describes them.

## Stages
1. **Collect transcripts** — `data_pipeline/youtube.py`. Priority: strategy-titled long videos → other long → shorts.
   YouTube rate-limits by IP: ~10s per request + 30-min cooldowns. Full run ≈ 12–15 h.
2. **Extract knowledge** — per transcript, structured JSON in `data/knowledge/<channel>/<id>.json`:
   strategy name, market, timeframe, indicators, entry rule, stop-loss rule, target rule, filters
   (time of day, trend, volume), risk management, psychology tips, quoted confidence/claims.
3. **Merge** — deduplicate into `knowledge/strategies.md` (one card per distinct strategy, with source video IDs).
4. **Codify & backtest** — convert each strategy with testable rules into code on our daily/intraday data.
   Record win-rate, avg R, max drawdown, sample size. Keep only strategies that beat baseline.
5. **Integrate** — add passing strategies to `signals.py` as named strategy signals shown on the dashboard
   ("Strategy: ORB breakout — 58% hit rate, 412 samples").

## Rules
- A claim from a video is a hypothesis until our backtest confirms it.
- Intraday strategies need 1m/5m history → run `prices.py intraday` daily (Yahoo keeps 7d of 1m).
