# Strategy Knowledge Base

Extracted from 1136 transcripts. Claims are hypotheses until backtested (see `knowledge/backtests.md`).

## Liquidity Sweep (33)
### Gold London-high liquidity sweep into bearish FVG short (Negative RRR)
- **Style / TF:** intraday · 1h, 15m
- **Indicators / concepts:** liquidity sweep, fair value gap (FVG), London high, New York session, negative risk-reward (large size, tight stop)
- **Setup:** Price trading above the London session highs; multiple liquidity sweeps during the New York session; price visits/returns into a bearish FVG (shown on the 'GOLD Trade Logic' card).
- **Entry:** Enter short on the new lows of the previous candle after price retraces into the bearish FVG, triggering the start of bearish movement.
- **Stop loss:** Not stated numerically (implied tight stop above the sweep per 'Negative RRR' framing).
- **Target:** Target 'smashed in a single candle'; chat claims first target hit, 60+ pips down from entry, then move to risk-free, 100+ pips captured. No numeric RR shown.
- **Filters:** New York session; requires prior London-high sweep.
- **Testable:** False — Concepts (FVG, liquidity sweep, London high, NY session) could be approximated from OHLCV, but the card gives no precise definitions, levels, stop or target, and the key evidence is screen text / chat screenshots, not quantified rules.
- **Claimed:** On-screen: '$8000+ Profit in Gold Trading'; chat tiles: 'Gold First Target Hit', '60++ Pips down from our entry', '100++ Pips captured'; a visible profit tile shows $275.00.
- **Source:** [$8000+ Booked in Gold Trading on Telegram Channel #trading](https://www.youtube.com/watch?v=0nYpFoCTA1Q&t=44s) [00:44]

### Half stop-loss cut on failed sweep short (NQ 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity sweep, support near entry
- **Setup:** Short NQ after liquidity hunt above zones and retest; an important support lies right near the entry.
- **Entry:** Sell on the retest after sweep (speaker admits slightly early entry).
- **Stop loss:** Original at the sweep high; if price fails to break the nearby support, cut at half SL rather than waiting.
- **Target:** Break of that support is the target trigger.
- **Filters:** US market open timing.
- **Testable:** False — Levels visual; the half-SL rule could be coded as: exit at -0.5R if price fails to break first support within N bars.
- **Claimed:** This instance lost (~$4,000 half SL).
- **Source:** [Psychology Behind My $60,000+ Gold Trade.](https://www.youtube.com/watch?v=1UZ-_nwjSDY) [00:00]-[02:01]

### Unicorn model / Silver bullet
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** liquidity sweep, market structure shift, displacement, fair value gap, order block, breaker block
- **Setup:** Step 1: liquidity sweep of a swing. Step 2: market structure shift (wick-based MSS, or CISD/CHoCH) Step 3: the shift happens with displacement (mostly large same-colour candles).
- **Entry:** Enter on the retest of an FVG (or order block) left by the displacement leg; if several FVGs, use the one that is respected.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Silver bullet = the same model occurring within 7:30-8:30 PM IST window, considered higher probability.
- **Testable:** True — sweep of swing high -> within N bars close below last swing low with >=k large bearish candles -> short limit at nearest bearish FVG in that leg; silver bullet: only if setup time between 19:30-20:30 IST.
- **Claimed:** Silver bullet setups described as very high probability.
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=3019s) [50:19]

### Sniper entry (liquidity sweep into order block, break of doji high)
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** liquidity sweep, order block, doji, confirmation
- **Setup:** Order block marked. Price first sweeps liquidity, then reaches the order block.
- **Entry:** On the lower timeframe a doji forms at the order block; buy only when a following candle breaks the doji's high (do not enter early on hope; wait through any red shake-out candle).
- **Stop loss:** At the proper low of the setup (not stingy).
- **Target:** Not stated (example stopped out).
- **Filters:** Said to work well in gold; stock indices respect retests more.
- **Testable:** True — Define bullish OB = last down candle before impulsive up move; require prior sweep of a swing low; when price enters OB and a doji (body < 0.1*range) prints, place buy stop at doji high; SL = setup low.
- **Claimed:** Example trade hit stop loss; speaker calls this normal.
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [05:06]-[06:08]

### Buy-side liquidity sweep and rejection (short)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, buy-side liquidity, previous day high, swing high, equal highs, rejection, orders as fuel
- **Setup:** Mark a liquidity area above price: previous day high, equal highs, swing high or session high, where orders (short sellers' stops, breakout buy-stops) cluster. Example zone: an earlier intraday high from Mon 19 Oct 2026.
- **Entry:** Market rallies into the marked zone to collect orders ('refuel'), is rejected, and then falls; the chart marks a horizontal tick at the base of the sweep candle and draws the sell move from there. The speaker explicitly says the specific entry point is taught in the full video, so no exact trigger is stated.
- **Stop loss:** Not stated; the sweep wick top sits just above the zone in the example.
- **Target:** Not stated; drawn arrows point first to the prior swing low and then lower (about 22,650, roughly 400 points from the zone).
- **Filters:** None stated.
- **Testable:** True — level = previous day high (or rolling swing high / equal highs). Short when high > level and close < level on the same or next bar (sweep + rejection). Stop = sweep bar high (+buffer); target = parameter (prior swing low or fixed R multiple) since none is given.
- **Claimed:** None
- **Source:** [Check the related video below for the full Liquidity Sweep strategy #trading #stockmarket](https://www.youtube.com/watch?v=7BtyEpuaNXE) [00:19]-[00:47]

### Sell-side liquidity sweep and reclaim (long)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, sell-side liquidity, previous day low, swing low, equal lows, reclaim
- **Setup:** Mark a liquidity area below price: previous day low, equal lows, swing low or session low (long holders' stops and sell-stop orders).
- **Entry:** Price trades below the marked low (sweep) and reclaims back above it (handout diagram 'sweep + reclaim'); speaker says the same thing happens upward too ('usi tarike se upar bhi jaata hai'). No chart example of the long side.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None stated.
- **Testable:** True — level = previous day low (or rolling swing low / equal lows). Long when low < level and close > level (sweep + reclaim). Stop = sweep bar low; target = parameter.
- **Claimed:** None
- **Source:** [Check the related video below for the full Liquidity Sweep strategy #trading #stockmarket](https://www.youtube.com/watch?v=7BtyEpuaNXE) [00:19], [00:37]

### NY-session liquidity sweep + 5-min IFVG short (Telegram post glimpsed at the end)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, inverse fair value gap (IFVG), bearish fair value gap (FVG) retracement, previous-candle low break entry, negative RRR strategy
- **Setup:** As listed in the Telegram post shown on screen: multiple liquidity sweeps in the NY session, then 5-minute IFVG confirmation.
- **Entry:** Price retraced into a bearish FVG, triggering the start of bearish momentum; entered on new lows of the previous candle.
- **Stop loss:** Not shown.
- **Target:** Not shown; post says the target was hit in a single candle. A 'Secret Point' line says the setup was posted based on a 'Negative RRR Strategy' (text cut off).
- **Filters:** New York session.
- **Testable:** False — Only a bullet-point trade recap is visible for under two seconds; sweep definition, IFVG/FVG construction, stop and target are not given, so it cannot be coded faithfully from what is shown.
- **Claimed:** Post claims 'Target Smashed in a single candle!!'; an accompanying terminal screenshot of XAUUSD positions is shown but its figures are not legible.
- **Source:** [Funded Friday can help you scale your Trading Career Faster🚀 #propfirm](https://www.youtube.com/watch?v=__Zfe8NI2rg&t=108s) [01:48]

### Higher-TF liquidity sweep, 5m pullback/retest short
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** liquidity sweep, false breakout, retest, fair value gap
- **Setup:** On 15m, price breaks out above a level and falls back below it (sweep). If price is already far from the level on 5m, do not chase.
- **Entry:** Wait for a pullback on 5m to the retest level / FVG just above, then short on breakdown after the retest.
- **Stop loss:** Above the retest/FVG area (visual).
- **Target:** Pre-defined target; hold to target. Move to breakeven only after 50% of target is reached.
- **Filters:** Once taken, do not reverse the trade on a big counter candle; hold per system.
- **Testable:** True — 15m: bar closes above swing-high level then a later bar closes back below it; on 5m wait for price to revisit the level (or bearish FVG) and close below it -> short; SL above retest high; BE when price reaches 0.5*target distance.
- **Claimed:** Gold 6 Oct trade claimed ~$299? / ~half-lakh profit (garbled figure); holding by system claimed to be the better decision ~80% of the time.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s) [06:07]-[07:09]

### NIFTY round-number liquidity sweep short
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, round number, zone, gap up
- **Setup:** Gap-up open prevents straight short. Mark zone; plan: if high breaks, buy the retest; if price rejects at the zone, sell. Price attempts breakout and fails.
- **Entry:** After a candle closes back below the round number, wait for one more confirming candle (to get a smaller stop), then short.
- **Stop loss:** Small, above the sweep (exact not stated).
- **Target:** Small target, about 45 NIFTY points in the example.
- **Filters:** NIFTY traded with small capital/small targets; retest trades said to work very well in Indian and US markets.
- **Testable:** True — 5m NIFTY: price trades above a round number (multiple of 100) near a zone then closes below it; next bar confirms (bearish close) -> short; SL = sweep high; TP = 45 pts.
- **Claimed:** None
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s) [10:13]-[11:14]

### NY-session sweep of London highs + bearish FVG/IFVG short (from promo Telegram post)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, London session high, NY session, inverse fair value gap (IFVG), bearish fair value gap
- **Setup:** London session highs are swept multiple times (liquidity sweeps) during the NY session.
- **Entry:** After a 5-minute IFVG confirmation and price retracing into a bearish FVG, enter short when price makes a new low below the previous candle's low.
- **Stop loss:** Not shown.
- **Target:** Not shown (post says target was hit in a single candle).
- **Filters:** NY session; London highs as the liquidity reference.
- **Testable:** False — Entry logic is codeable (London high = max(high) during London hours; NY bar high > London high then close back below; detect bearish FVG on 5m: high[t] < low[t-2]; short when low < low[t-1] after retrace into FVG), but stop and target are not shown, so a full backtest needs assumptions.
- **Claimed:** Telegram post claims 'Target Smashed in a single candle!!' for one trade.
- **Source:** [Forex Beginners Must Know This: Importance of SL 🚨](https://www.youtube.com/watch?v=A6a3tjjp5xY&t=51s) [00:51]

### Long after liquidity sweep of lows (shown, not explained)
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity sweep, risk-reward ratio
- **Setup:** Price dips below recent lows into the stop zone (caption 'Sweep') then reverses upward.
- **Entry:** Long position already open; trigger not shown.
- **Stop loss:** Red zone below entry; one tool label reads 'Stop 1.359 (0.03%)', amount 750 (small text, partly legible).
- **Target:** Target 11.442 (0.277%), amount 2284.46; closed RR 5.14.
- **Filters:** None stated.
- **Testable:** False — Not testable as shown: entry trigger and sweep definition are not given on screen.
- **Claimed:** Overlay: '56 Thousand Dollars' (+56,336.50 P&L).
- **Source:** [One of My Most Exciting Live Trades 🔥 #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=b04gyLw4itU) [00:00]-[00:12.5]

### BTC long after sweep of lower zone and break back above zone (example trade)
- **Style / TF:** intraday · intraday (likely 5m)
- **Indicators / concepts:** Volume, horizontal zones (purple boxes), moving-average-like line, liquidity sweep, volume spike, zone breakout, risk per trade
- **Setup:** Price drops sharply into a lower purple zone with a large volume spike (long lower wick around 20:00), then recovers.
- **Entry:** Long as price breaks back above an upper zone (entry near the zone, ~81,290 visible on the price scale).
- **Stop loss:** Below the entry zone (red stop box; a red price label ~81,114 visible).
- **Target:** Green target box up to ~81,700 (approx. RR 2+ from box proportions).
- **Filters:** Use BTCUSDT.P (Binance perpetual) data for volume; risk caps RPD $5,000, RPT $1,500.
- **Testable:** False — Only one chart example with no stated rule; zones are hand-drawn. Approximation: after a bar with volume > k*avg and lower wick into a prior support zone, go long on close above the nearest overhead zone, stop below zone, target 2R.
- **Claimed:** None
- **Source:** [Did you know about this? Let me know in the comments!](https://www.youtube.com/watch?v=b5L4tQQE84s) [00:00]-[00:25]

### Liquidity-sweep + support long on gold (1-min)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity sweep, support, new high / break of high, risk-reward box
- **Setup:** On the 1-minute gold chart, wait for price to sweep liquidity (take out a prior low) and then react off a support level.
- **Entry:** Go long after the liquidity sweep holds support and price pushes to make a new high (presenter enters as market breaks higher). Exact trigger not numerically stated.
- **Stop loss:** Below the swept low / support; drawn as a red risk box (exact price not legible).
- **Target:** Upside target drawn with the position tool; RR ratios ~1.0-2.5 visible on different setups.
- **Filters:** Trade taken intraday on the 1-min; requires a clear liquidity sweep then support reaction before going long.
- **Testable:** False — Liquidity-sweep-then-reclaim is codeable in principle (new low below prior swing low, then close back above it and break prior high), but the short gives no precise level, stop or target, so not reproducible as stated.
- **Claimed:** On-screen: XAUUSD buy 10 lots, profit +$19,040 (title/overlay '$19,000+ BOOKED LIVE ON YOUTUBE').
- **Source:** [Hitting targets LIVE with you all hits different. #trading](https://www.youtube.com/watch?v=F1y8644sruM) [00:10]-[00:41]

### Previous day high/low liquidity sweep reversal
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** previous day high, previous day low, session breaks, liquidity sweep, sell-side/buy-side liquidity, fair value gap, dealer hedging
- **Setup:** Mark previous day high and low using wicks (not bodies) with session breaks enabled. For gold (24h, no central exchange) ignore previous day open/close; for NASDAQ/Nifty open/close are also relevant.
- **Entry:** Trade only after price sweeps beyond PDH (short) or PDL (long) and reverses; 'never trade on the touch' — touch entries are low quality. Example: after sweep/breakdown, short on retest of a fair value gap; a 5m chart can refine entry. Example of shorting a 5m candle that swept the high.
- **Stop loss:** Not precisely stated for this setup (beyond the swept extreme implied; examples visual).
- **Target:** Opposite side; in an example after buying the low sweep the next-day target was the day's high (high swept next day).
- **Filters:** Avoid odd hours (e.g. midnight examples called not tradeable); event candles noted; one trade per day suggested.
- **Testable:** True — pdh=prev_day.high; pdl=prev_day.low; short if high>pdh and close<pdh (5m/15m); long if low<pdl and close>pdl; target=opposite day extreme; restrict to session hours
- **Claimed:** Speaker says in reviewed examples 'not a single SL hit yet' but also says win rate is not 100%.
- **Source:** [How to Use Liquidity in Trading? || Masterclass](https://www.youtube.com/watch?v=IOBoaM71MUA) [05:05], [08:09]-[13:13]

### Current day high/low sweep with ATR range filter
- **Style / TF:** intraday · 5m, 15m, 1d
- **Indicators / concepts:** ATR (daily), current day high, current day low, liquidity sweep, round number, trap vs retest trader
- **Setup:** Compute daily ATR on the daily timeframe only (gold ~ $80-108). Current day high/low are only valid liquidity levels once the day's high-low range has reached ATR minus 20-30% (e.g. ATR 100 -> ~70; ATR 80 -> ~50-60). If the range is still small (e.g. $20-30 vs ATR 80), do not fade the level — breakout is possible instead, or better skip.
- **Entry:** After the sweep of CDL (for long), wait for price-action confirmation: a candle closing back above the level (a green 5m candle without closing above the level is not enough). Do not switch to trading a retest if you are a sweep/trap trader.
- **Stop loss:** Below the swept low with a buffer, not glued to it: e.g. if logical SL is 4304, place at least $3 lower, beyond the 4300 round number.
- **Target:** Not specified numerically; example worked on 15m giving 'big SL, big target' and a large RR move.
- **Filters:** Timing matters; check range vs ATR at the time of trade; news can break levels.
- **Testable:** True — atr=ATR(daily,14?); day_range=high_so_far-low_so_far; if day_range>=0.7*atr: long if low<cdl_prev and close>cdl_prev; sl=swept_low-buffer(beyond round number); short mirror at CDH
- **Claimed:** None
- **Source:** [How to Use Liquidity in Trading? || Masterclass](https://www.youtube.com/watch?v=IOBoaM71MUA) [13:13]-[20:23]

### Nifty 5m liquidity sweep at PDH/PDL/PDC, equal highs/lows, 1H swings
- **Style / TF:** intraday · 5m, 1h
- **Indicators / concepts:** previous day high/low/close, 200 moving average / EMA (confluence), liquidity sweep, buy-side liquidity, sell-side liquidity, equal highs/lows, breakout-retest, round numbers, gap-up retest
- **Setup:** Mark only: PDH, PDL, PDC (zone between close body and wick), equal highs/equal lows touched at least twice, and 1-hour swing highs/lows. Buy-side liquidity sits at resistance/sideways tops; sell-side liquidity at support/sideways bottoms. Confluence of several (e.g. zone + PDC + swing high + EMA/200 MA) strengthens the trade.
- **Entry:** Wait for price to sweep the level (go beyond and come back) and enter in the reversal direction, e.g. after rejection from the level and EMA, enter when a candle closes back inside (below for short / above for long). Alternatively trade breakout-and-retest of the level. Do not trade the first candle of the day; never enter a direct breakout.
- **Stop loss:** Not stated explicitly (beyond the sweep implied; examples visual). Speaker accepts that a first attempt can hit SL and re-enter on the next sweep.
- **Target:** Round numbers mentioned as targets; for option buyers prefer setups that reach target quickly.
- **Filters:** 5-minute timeframe; skip first candle; avoid session high/low levels in Indian market; max 1-2 trades per day.
- **Testable:** True — 5m Nifty: levels = [pdh, pdl, pdc_zone(close..wick), equal highs/lows (>=2 touches within tol), 1h pivots]; skip bar 09:15; short if high>level and close<level (optionally near EMA/SMA200); long mirror; tp=nearest round number (e.g. multiple of 50/100) or next level; sl=sweep extreme (assumption)
- **Claimed:** Live example on PDC: one SL then two targets that day; examples from PDF claimed to be recent and real (dates shown).
- **Source:** [Best Nifty Intraday Trading Strategy || Beginner's Guide](https://www.youtube.com/watch?v=iTWMIaqYLJg) [02:01]-[06:08]

### Liquidity sweep / trap trade
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, trap trading, stop hunt, false breakout
- **Setup:** Level built from turning points (e.g. resistance in a falling market). Price breaks out through it with a strong candle (luring breakout buyers / hitting sellers' stops).
- **Entry:** When the breakout fails - a wick forms and a red candle brings price back inside the level - sell (mirror for buys).
- **Stop loss:** Not specified (implied above the sweep wick).
- **Target:** Not specified.
- **Filters:** None stated.
- **Testable:** True — Bar t closes above zone_high; within next 1-2 bars a bar closes back below zone_high with upper wick -> short; SL = sweep high; TP = 2R.
- **Claimed:** Ranked #1, 'one of the best strategies of all time' (no numbers).
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [48:55]-[49:55]

### Long after liquidity sweep below zone with strong bullish candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity sweep, demand zone, reversal candle
- **Setup:** Price in downtrend sweeps below prior lows into an orange zone around 19:00 on chart.
- **Entry:** Long after a large bullish (blue) candle closes back above the swept low; purple box marks entry zone (subtitle 'Thik hai long side ka').
- **Stop loss:** Below the sweep low / purple zone (exact value not shown).
- **Target:** Not stated; partials appear closed while P&L ranges +6,016 to +8,072; subtitle 'Do scalp'.
- **Filters:** None shown.
- **Testable:** False — Visual-only zones; approximate as: low < prior swing low, then bullish candle closes above prior swing low -> long, stop below sweep low.
- **Claimed:** Floating/closed P&L shown about +7,000 to +8,000.
- **Source:** [4 Trades, 4 Green ✅ Booked $32,000+ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=nPjIQcMSNhk) [00:34-00:51]

### NIFTY PDL sweep + inverted H&S, buy only on new high (3m)
- **Style / TF:** intraday · 3m
- **Indicators / concepts:** liquidity sweep, previous day low, inverted head and shoulders, pullback retest
- **Setup:** NIFTY at important support; opens near a marked zone, dips below it sweeping previous day low, forms support, then green candles; allow pullback and retest forming an inverted head and shoulders.
- **Entry:** Enter only when price makes a new high (do not buy at the top of the initial green candles).
- **Stop loss:** Small stop (about 41 points stated).
- **Target:** About 80 points sought; small stop and small target without compromising RR (~1:2).
- **Filters:** Reduced capital during losing streak.
- **Testable:** True — 3m: low < prev_day_low then close back above; after pullback that holds above sweep low, long on break of the post-sweep high; SL ~41 pts, TP ~80 pts.
- **Claimed:** About Rs 6.5 lakh profit booked (captions unclear) using ~Rs 4 lakh capital.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=547s) [09:07]

### Sell before/into NFP expecting a sweep lower (discretionary)
- **Style / TF:** intraday · 1d, 5m
- **Indicators / concepts:** liquidity sweep, news trading (NFP), DXY correlation, prior high resistance
- **Setup:** DXY daily chart has rallied straight back up to a prior swing high (horizontal line drawn at the old high); trader reads the dollar move as implying the traded instrument goes down.
- **Entry:** Sell position opened before the NFP release (captions 'sweep', 'to mera sell karke', 'NFP pe market aur boom'); exact trigger not visible.
- **Stop loss:** Red risk zone drawn above entry on the position tool; exact level not readable.
- **Target:** Green reward zone below entry on the position tool with a projected sweep drawn down below the recent low; exact level not readable.
- **Filters:** Held through the NFP (US Non-Farm Payrolls) news event.
- **Testable:** False — Not testable from OHLCV alone: discretionary read of DXY vs instrument and news timing; levels are not stated.
- **Claimed:** Open profit shown up to about +9,132 USD before a news spike reversed it; outcome labelled 'WASTED'.
- **Source:** [Unexpected moments like this are very Normal in Trader’s life.](https://www.youtube.com/watch?v=ShDQmkCNIJE) [00:06]-[00:57]

### Liquidity sweep + VWAP (breakout or VWAP-as-target mean reversion)
- **Style / TF:** intraday · 3m, 5m, 15m
- **Indicators / concepts:** VWAP (no bands), liquidity sweep, double/triple bottom, mean reversion, trap
- **Setup:** Support/resistance zone (e.g. double or triple bottom formed by wicks). Price traps the level by sweeping below it (liquidity sweep).
- **Entry:** After the sweep, when the candle closes back (or on breakout/retest after the sweep), buy. Either a retest or a liquidity sweep is required. If VWAP is near, treat as breakout trade in VWAP's favour; if VWAP is away, use it as target.
- **Stop loss:** Not explicitly stated (beyond the sweep implied but not said).
- **Target:** VWAP as target when price is away from VWAP, taken at about 1:2; market is attracted to VWAP.
- **Filters:** For buys, price above VWAP or VWAP above as target; for sells, below VWAP or VWAP below as target.
- **Testable:** True — Detect equal lows (double/triple bottom); bar low < zone low then close > zone low = sweep; enter long next bar (or on retest); if vwap > entry and (vwap-entry) >= 2*(entry - sweep_low) set TP=vwap; SL below sweep low (assumption, not stated).
- **Claimed:** None
- **Source:** [How to Use VWAP for Intraday Trading? || Beginner's Guide](https://www.youtube.com/watch?v=T04vDiuAG4w) [03:02]-[05:04]

### Liquidity sweep of equal lows + close back inside, in bullish impulse
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, internal liquidity, equal lows / double bottom, 50% of impulse, stop hunt
- **Setup:** Strong bullish impulse leg; price holds in the upper half (above 50%) of that leg. Within the post-impulse range there is a clear support made of equal lows (double bottom), marked as internal liquidity.
- **Entry:** Price trades below the equal-low support (sweep) and then a candle closes back above/inside the level; buy after that close (captions 'level ke baahar gaya', 'aur andar close de diya', 'buy karni hai').
- **Stop loss:** Below the low of the sweep wick ('yeh apan stop-loss daalenge'); in the example, stop 8.4 pts (0.208%).
- **Target:** Risk-reward box shown first at 1:1 (target 12.6 pts = 0.313%, stop 12.6) and then 1:1.5 (target 12.6 pts, stop 8.4); caption 'kam se kam' (at least) suggests a minimum RR.
- **Filters:** Higher context bullish: big impulse up and price staying above 50% of it; 'big traders' assumed to be on the bullish side (captions 'Bade trader aaye', 'Bullish side trade karne').
- **Testable:** True — On 5m: find impulse leg (e.g. move >= X% within N bars); require close > impulse_low + 0.5*(impulse_high - impulse_low). Find two swing lows within tolerance (equal lows) after the impulse -> level L. Signal when a bar's low < L and close > L (or next bar closes > L). Entry at close; stop = sweep low - buffer; target = entry + 1.5*(entry - stop).
- **Claimed:** Example trade hit target; RR 1:1.5 shown (Closed PnL 12.6 on the position tool).
- **Source:** [Day 41: Enter With Big Players After Liquidity Sweep 📊](https://www.youtube.com/watch?v=T9w_j3qyb14) [00:20-01:03]

### Contestant swing entry: PDL sweep + 15m hammer (gold long)
- **Style / TF:** swing · 15m
- **Indicators / concepts:** previous day low, liquidity sweep, hammer
- **Setup:** Gold sweeps previous day low.
- **Entry:** Buy on a strong hammer candle on 15m after the sweep.
- **Stop loss:** Not stated.
- **Target:** 1:1.6 RR.
- **Filters:** None
- **Testable:** True — if low < prev_day_low and 15m candle is hammer closing above prev_day_low -> long; target 1.6R.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 1 || Booming Bulls](https://www.youtube.com/watch?v=vQ33R1JwjFs&t=245s) [04:05]

### Wait for confirmation after a liquidity sweep (concept only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** volume, liquidity sweep, liquidity grab, stop-loss hunting, fake breakout, support/resistance
- **Setup:** Price breaks a visible support or resistance level where retail stop losses are expected to sit (gold resistance and bitcoin support are the caption examples).
- **Entry:** Captions say experienced traders do not enter on the breakout immediately; they wait for confirmation, the market reaction and volume. The exact confirmation trigger is not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown; captions say that after the sweep the market recovers and moves the other way.
- **Filters:** Volume observation is mentioned; no numbers given.
- **Testable:** False — Only a generic idea: level break followed by a close back inside the range. The video gives no confirmation rule, volume threshold, stop or target, so it cannot be coded as stated.
- **Claimed:** None
- **Source:** [What Is Liquidity Sweep in Trading? (Easy Explanation)](https://www.youtube.com/watch?v=WaW2vvqONI4) [00:03]-[01:06]

### Higher-timeframe zone + lower-timeframe liquidity sweep trap buy (Dow Jones)
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** liquidity sweep, trap, multi-timeframe confirmation, prior reversal zone
- **Setup:** Mark zone where the market last reversed properly, also a liquidity level.
- **Entry:** On 5m, the same structure seen on the higher timeframe: liquidity swept, trap formed, strong 5m candle -> buy.
- **Stop loss:** Not stated.
- **Target:** Not stated; went straight to target.
- **Filters:** He notes a similar 1m signal earlier was a fake; 5m confirmation worked.
- **Testable:** False — Zone derived visually from prior reversal; could approximate as prior swing low zone with 5m sweep-and-reclaim, but not specified.
- **Claimed:** Good profit on this trade.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28) [08:07]-[09:08]

### Gold liquidity sweep of equal lows into lower order block - buy
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** volume (shown on some frames), liquidity sweep, equal lows, order block, support break / fake breakdown, risk-reward
- **Setup:** Gold in an intraday uptrend forms a consolidation with repeated lows on a horizontal support line (three lows circled on chart); a demand/order-block zone (purple box) sits below that support, created at the base of the prior impulse up.
- **Entry:** Telegram plan text: if the market breaks down and takes the liquidity of recent levels and then bounces back from the lower OB, buy. On chart the long entry is placed around the swept support line after price wicks below the equal lows toward the OB and closes back up.
- **Stop loss:** Below the reaction low / within-below the order-block zone; long-position tool shows stop about 5.7-5.9 points (~0.14% on gold futures), risk amount 750 per trade.
- **Target:** Fixed large target near the prior swing high / above; tool shows RR about 4.8 at entry and 5.4 on a later reading (target ~29-35 points). An earlier example on screen showed RR 1 (target 16.6, stop 16.6).
- **Filters:** Gold, New York-hours session in IST evening (~18:00-19:30 IST on chart). Higher-level context of prior uptrend.
- **Testable:** True — 5m bars: define support = level touched by >=2-3 swing lows within N bars (equal lows within tolerance); define OB = last bearish candle range before the impulse that created the range. Signal: low < support_level (sweep) and close > support_level, with low within or above OB. Long at close; stop = min(sweep_low, OB_low) - buffer; target = entry + 4.8*risk (or prior swing high).
- **Claimed:** Title claims 'high accuracy'; no numeric win rate shown. Closed P&L 16.6 points on one example; target hit on the live trade.
- **Source:** [My High Accuracy Gold Trading Strategy || Live Trading Example](https://www.youtube.com/watch?v=XOAPW8nUYSk) [00:20]-[07:54]

### 15m liquidity sweep back into zone, buy on new high (BTC)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** liquidity sweep, zone reclaim, breakeven
- **Setup:** Downside liquidity sweep on 15m, price returns to the same zone.
- **Entry:** Buy when price makes a new high after returning.
- **Stop loss:** Below sweep; moved to breakeven and was taken out.
- **Target:** Not specified.
- **Filters:** Counter-trend in a falling market; result was breakeven.
- **Testable:** True — Wick below swing low then close back inside zone; buy on break of post-sweep high; SL below sweep low.
- **Claimed:** Breakeven.
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA) [03:01]-[04:02]

### NY-session liquidity sweep + bearish FVG retrace short (from Telegram promo screenshot)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** liquidity sweep, inverse fair value gap (IFVG), fair value gap, negative RRR strategy
- **Setup:** Multiple liquidity sweeps during the New York session; 5-minute IFVG confirmation; price retraces into a bearish FVG, which the post says triggers bearish momentum.
- **Entry:** Enter short on new lows of the previous candle.
- **Stop loss:** Not visible.
- **Target:** Not visible; post says 'Target smashed in a single candle'. It mentions a 'Negative RRR Strategy' but the text is cut off.
- **Filters:** New York session only.
- **Testable:** True — On 5m bars in NY session: detect sweeps (high > prior swing high then close back below); detect bearish FVG (low[i-2] > high[i]); after an IFVG confirmation, when price retraces into the bearish FVG, sell stop at low of previous bar. Stop/target must be assumed.
- **Claimed:** 'Target Smashed in a single candle!!' (single example, promotional).
- **Source:** [Natural gas prices jumped ~60% in 48 hours amid record cold and soaring demand! #naturalgas](https://www.youtube.com/watch?v=Z4ohlP8M-8s&t=43s) [00:43]

### Sell after wick sweeps above recent high (liquidity)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity sweep, stop hunt above high
- **Setup:** After the up-move, price makes a wick above the recent high (yellow line at the top); the speaker circles the wick tip.
- **Entry:** Short placed at the swept high; audio (garbled) indicates a sell trade is taken here.
- **Stop loss:** Above the wick high (screen: about 3.5-4.8 points).
- **Target:** Below entry; screen RR about 1.0-1.4. Audio says the target is reached easily.
- **Filters:** None stated.
- **Testable:** True — 1m bars: if high > recent swing high and close < that swing high (wick above), short at close; stop = bar high + buffer; target = entry - 1 to 1.4 x risk. Rule inferred mainly from drawing; audio confirms only that a sell is taken.
- **Claimed:** Speaker says the target is hit easily; single example, no stats.
- **Source:** [Master Liquidity In Easy Way](https://www.youtube.com/watch?v=tusVNoLjnoM) [01:05]-[01:20]

### Pending-high liquidity sweep buy
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity sweep, pending liquidity, fresh high, trap, M pattern
- **Setup:** Market in a strong uptrend. The high above must be fresh/untaken (not a high that price already returned to). Price retraces and breaks a previous support/low, creating liquidity below.
- **Entry:** On the liquidity sweep, enter on a green candle or above the high of the green candle after the low is swept.
- **Stop loss:** Not explicitly stated (implied below the swept low).
- **Target:** The pending (fresh) high above. If the market has trapped twice (two sweeps), target becomes the major high; he exited 75% at the near high and kept 25%. Rejects fixed 1:2/1:3 RR - market targets highs, not ratios.
- **Filters:** Strong uptrend; upper liquidity must still be pending; market rarely falls from a single high in an uptrend (expects M pattern / second attempt).
- **Testable:** True — Uptrend; let H = most recent swing high not yet exceeded; if low < previous swing low (sweep) and H still intact, enter long on break of next green candle's high; SL = sweep low; TP1 = H (75%), TP2 = higher major swing high (25%).
- **Claimed:** Two examples cited with 1:4 RR to exact target; a skipped first trap was a 3% move.
- **Source:** [Liquidity Pending Orders Strategy | How It Works](https://www.youtube.com/watch?v=Luct5DS60v4&t=48s) [00:48]

### Short after sweep of prior high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity sweep, equal/prior high, reversal
- **Setup:** Price runs above the prior high line (circled at the wick).
- **Entry:** Short after the poke above the high (~22:15-22:18).
- **Stop loss:** Above the sweep high (stop ~3.5-4.8 points).
- **Target:** Back down to the pullback-low line (~4,878).
- **Filters:** None visible.
- **Testable:** True — If high > prior pivot high and close < prior pivot high -> short at close; SL = sweep high + buffer; TP = most recent higher low. RR shown about 1-1.4.
- **Claimed:** Box shows RR 1.0-1.4; open P&L slightly negative when drawn.
- **Source:** [Master Liquidity Easy Way](https://www.youtube.com/watch?v=sOTpWhWCVr4&t=65s) [01:05]

### Obvious-level stop hunt into demand zone (SMC trap)
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** liquidity sweep, stop hunt, demand zone, break of structure, support-resistance flip
- **Setup:** 1) Prior structure break upward from a sweep low creates a demand zone (the base of the impulsive move). 2) A multi-touch (3+) support forms above it — obvious retail level with stops beneath.
- **Entry:** Do not buy the obvious support. Wait for price to break below it (stop hunt) and reach the demand zone; buy inside the demand zone.
- **Stop loss:** Below the demand zone.
- **Target:** Above the obvious level / next resistance where opposing stops sit; visual RR about 1:3.
- **Filters:** Level must be 'obvious' (3+ equal touches). Mirror logic for shorts at supply.
- **Testable:** True — Detect equal lows (>=3 touches within tolerance) above a demand zone defined by the low of the last impulsive leg that broke a prior swing high. Long when price trades into demand zone after breaking the equal lows. SL zone low - buffer; TP next swing high.
- **Claimed:** None
- **Source:** [Gold scalping secret (Smart Money ka Trap)](https://www.youtube.com/watch?v=-0LWyewSWzw) [00:00]-[01:10]

### PDL sweep + index/option divergence (call buy)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** previous day low, ATM option premium chart, liquidity sweep, previous day low, double bottom, index-option divergence
- **Setup:** Opening 30 minutes: NIFTY falls and sweeps just below the previous day's low (stop-loss liquidity under PDL).
- **Entry:** On the retest, NIFTY forms a higher low (does not break the sweep low) while the ATM call premium prints a lower low. Buy the ATM CE at that point (~09:43 in example).
- **Stop loss:** Just below the option premium's new low (~4.4% of premium in example); equivalently below NIFTY sweep low.
- **Target:** Large RR box shown (>1:5); NIFTY rallied back to the morning high area.
- **Filters:** First hour after open; level must be the previous day low.
- **Testable:** True — Index part testable on 1m/5m OHLCV: low < PDL, then within N bars a higher low that holds above sweep low and close > PDL -> long, SL below sweep low. Option divergence part needs historical option premium data (not available free).
- **Claimed:** None
- **Source:** [Nifty Secret Revealed](https://www.youtube.com/watch?v=qx16jIz1qjo) [00:13]-[01:16]

## Liquidity (26)
### Fibonacci extension + liquidity targets on Gold/US30 (hinted, not fully specified)
- **Style / TF:** intraday · 5m, 15m, 30m
- **Indicators / concepts:** Fibonacci extension (0.5, 1.27, 1.42, 1.62, 2.0), EMA (unspecified length), liquidity, swing high/low, position sizing via long/short tool
- **Setup:** A prior swing is used to draw Fibonacci levels; a 'Liquidity' level is marked above/below price; entry zone near a swing low with an EMA beneath.
- **Entry:** Not explicitly stated in frames; a long-position tool is placed from a swing-low area.
- **Stop loss:** Red box below entry on the position tool (exact level not legible).
- **Target:** Green box toward higher Fibonacci extensions / liquidity (First Target then Final Target per Telegram), RR not stated.
- **Filters:** None stated beyond intraday US-session index/gold trading.
- **Testable:** False — Entry/stop/target levels and exact Fib anchors and EMA length are not legible or stated; cannot be coded faithfully from frames.
- **Claimed:** 'Dow Jones First Target Hit', 'Dow Jones Final Target Smashed' (promotional, verbatim meaning)
- **Source:** [Live Trading Profit in NASDAQ! Shared in telegram!](https://www.youtube.com/watch?v=P5MJ8_405fo) [00:26]-[00:59]

### Horizontal-level breakdown short (liquidity sweep then sell)
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** liquidity, support/resistance level, breakdown, horizontal level mark
- **Setup:** Price trading near a pre-marked horizontal level with visible liquidity; speaker says 'level mark kar diya, be ready'
- **Entry:** Sell on breakdown of the marked level ('breakdown ho raha hai'); enter with a fixed lot size (mentions 5 lot)
- **Stop loss:** Fixed stop above entry; order panel shows a defined Stop price (e.g. Stop 6.256) and an SL leg with a USD risk amount
- **Target:** Fixed target below entry; panels show Risk/Reward ratios of ~3.56 and ~10.38 and Target amounts
- **Filters:** None explicitly stated from frames
- **Testable:** False — Concept is codeable in principle (short on close below a marked horizontal level with SL above level, target at fixed RR), but the exact level-selection and liquidity criteria are discretionary and not specified, so not reliably testable from OHLCV alone
- **Claimed:** 'Booked $170,000+ Live on YouTube'; individual trade P&L overlays shown (e.g. +13,270, +26,933, +173,757); not verifiable
- **Source:** [Booked $170,000+ Live on YouTube](https://www.youtube.com/watch?v=tJcLP3UDE7w) [00:16]-[00:52]

### Prior swing-high liquidity break (gold 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, prior swing high, breakout, pullback / higher low
- **Setup:** Horizontal line drawn at an earlier swing high (marked as the 'liquidity' level); price trends back up toward that level from below.
- **Entry:** Not stated on screen. Drawings show price making a small pullback/higher low under the level and then closing above the line (00:36-00:43).
- **Stop loss:** Not shown. A short horizontal tick is drawn under the pullback low at 00:36, possibly a reference point; purpose unknown.
- **Target:** Not shown. Examples show price continuing to a new high after the break (00:45-00:51).
- **Filters:** None visible.
- **Testable:** False — Hypothesis only: track last N-bar swing high on 1m; flag close > swing_high after a higher low formed below it. Direction of trade, entry, stop and target unknown without audio.
- **Claimed:** None
- **Source:** [liquidity hidden trick](https://www.youtube.com/watch?v=-ZCpQybWr_g&t=9s) [00:09]

### Wick-low / swing-low liquidity lines on 1m chart
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, wick low, swing low, double bottom (W), liquidity revisit
- **Setup:** Mark a horizontal line at the low of a sharp long-wick spike candle, or at a swing low / base of a consolidation (as drawn on screen).
- **Entry:** Not shown. Examples show price returning to the drawn line; one example measures from the touch of the line upward.
- **Stop loss:** Not shown.
- **Target:** Not shown. Measured example: +17.37% in 21 one-minute bars after the line was touched.
- **Filters:** None visible.
- **Testable:** False — Level detection is codable (e.g. low of bars whose lower wick > k x body; pivot lows), but the trade direction, entry trigger, stop and exit are not shown on screen, so no trade rule can be coded yet.
- **Claimed:** Single on-screen measurement: 0.004312 (+17.37%), 21 bars, 21 min, Vol 126.29M from a line touch.
- **Source:** [Liquidity Pro In 60 Seconds](https://www.youtube.com/watch?v=aiK92tkJC34&t=24s) [00:24]

### Liquidity sweep of swing high/low then reversal
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, liquidity sweep, swing high, swing low
- **Setup:** A horizontal level marked at a prior swing high (gold) or swing low (BTC). Price trades beyond that level (circled wick/candle) and then reverses sharply (gold: large red candle down from above the level; BTC: V-shaped turn with an up arrow drawn from below the level).
- **Entry:** Gold example: short position tool placed after the sweep and bearish move, entry just below the swept high. Exact trigger candle not stated on screen.
- **Stop loss:** Red risk box from entry up to just above the swept high (above the circled sweep wick).
- **Target:** Green reward box down toward the circled low / lower circled prior low (marked with a horizontal line and circle at the bottom). RR not stated.
- **Filters:** None visible.
- **Testable:** True — swing_hi = pivot high level; sweep = high > swing_hi and close < swing_hi (or followed by a strong bearish candle); short at next bar, SL = sweep high + buffer, TP = most recent prior swing low below. Mirror for longs at swept swing lows. Trigger/TP choice inferred from drawn boxes, not stated.
- **Claimed:** None
- **Source:** [Liquidity Deep Concept Explained 📊](https://www.youtube.com/watch?v=K_BbhZoUM7c&t=19s) [00:19]

### Do not take liquidity-sweep long at a level after the range high has been swept (visual, unconfirmed)
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, liquidity sweep, range high sweep, trade avoidance
- **Setup:** Price rallied, formed a range whose high was poked (circled), then dropped back down to a prior horizontal level (yellow line).
- **Entry:** None - an up-arrow drawn from the yellow level is crossed out with an X, suggesting no long there.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Unknown without audio.
- **Testable:** False — Not codeable as shown: the condition that makes the trade 'avoid' is not visible on screen; only an X over the long idea is drawn.
- **Claimed:** None
- **Source:** [When Avoid Liquidity Trades](https://www.youtube.com/watch?v=QY52H4w5phg) [00:09]-[00:57]

### Level-to-level liquidity flow toward 'destiny' high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, fight between buyers and sellers at a liquidity level, prior swing highs as targets, destiny level, break of structure
- **Setup:** Price sells off, forms a low and starts rallying. Mark each prior swing high of the sell-off as a liquidity level, and the origin high of the sell-off as 'destiny'. Speaker: the market always plays on liquidity.
- **Entry:** Not stated. Audio only says buyers 'won the fight' when price broke up through the liquidity level.
- **Stop loss:** Not stated.
- **Target:** Not stated in audio. On screen: next prior swing high above price, with the 'destiny' line at the sell-off origin as the final reference.
- **Filters:** None stated.
- **Testable:** False — Entry and stop not given. Could be studied as: after a swing low, when close breaks above the nearest prior lower high (buyers win the fight), measure probability of reaching the next prior lower high and the sell-off origin high.
- **Claimed:** None
- **Source:** [Master The Liquidity Flow 🚀](https://www.youtube.com/watch?v=SIbxuX4RwFk) [00:00]-[00:21]

### Sweep of prior highs (liquidity grab) then short to lower level
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** liquidity, liquidity sweep above prior highs, top formation, support level target
- **Setup:** A level of prior highs is marked (yellow line) above price after an uptrend; a lower horizontal level (white line) is marked below.
- **Entry:** Visually: after a candle wicks above the yellow prior-high line and fails to hold (circled candle), the top is taken as in place and a short/down move is measured from it. Exact trigger not stated without audio.
- **Stop loss:** Not shown on screen.
- **Target:** Measure tool drawn from the swept high down to the white horizontal line (shown -1.79, -2.05%, 16 bars, 4 h on 15m).
- **Filters:** None visible.
- **Testable:** True — level = max(high over prior N bars excluding last k); if high[t] > level and close[t] < level: short at close[t]; target = lower horizontal support (e.g. prior swing low / range low); stop = high[t] (assumed, not shown).
- **Claimed:** Example on chart only: -2.05% move over 16 bars (4 h) after the sweep.
- **Source:** [Liquidity: Catch Top& Bottom](https://www.youtube.com/watch?v=Tl7-0SsFPn4) [00:21]-[01:27]

### Range high/low as liquidity (shown, rule unstated)
- **Style / TF:** swing · 1h
- **Indicators / concepts:** liquidity, support and resistance, range high, range low, double bottom tag, wick above range high
- **Setup:** Visual only: price in a range between a marked swing high and swing low; second test of the low dips to/just under the low line and then rallies to the high.
- **Entry:** Not stated.
- **Stop loss:** Not stated.
- **Target:** Not stated; visual path goes from the range low back to the range high.
- **Filters:** None shown.
- **Testable:** False — Untestable as given: no entry/stop/target rule on screen. Candidate idea from the drawing: range_high = rolling swing high, range_low = rolling swing low; event when low < range_low and close > range_low (sweep), then track whether price reaches range_high.
- **Claimed:** None
- **Source:** [Liquidity vs Support Resistance 📊](https://www.youtube.com/watch?v=TrFaJNXHZSU) [00:04]-[00:54]

### Buy green candle at liquidity line (pullback low) targeting swing high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, liquidity level (yellow line), pullback, swing high target
- **Setup:** Strong up-move from a low zone breaks above an earlier high; a yellow line is drawn at the pullback low, which the speaker calls the liquidity level. Price comes back to touch this line.
- **Entry:** Audio: once price touches the liquidity (yellow) line, one green candle at that level is enough to buy ('even with eyes closed').
- **Stop loss:** Very small stop just below the yellow line / pullback low (screen: about 1.7-2.2 points, 0.035%-0.045%). Audio mentions a small stop; wording partly unintelligible.
- **Target:** Audio: expect the swing high as target; risk/reward stated as about 1:4.8. Screen readouts show RR 1, 2.23, 2.62, 4.78, 4.82.
- **Filters:** None stated; no indicators used by design.
- **Testable:** True — 1m bars: swing_high = prior pivot high; after close > swing_high, mark pullback low L (pivot low). When a later bar's low <= L (touch) and that bar closes green (close > open) at/near L, buy at close; stop = L - small buffer (or bar low); target = most recent swing high or fixed 4.8R. Buffer and touch tolerance not stated.
- **Claimed:** Speaker says risk/reward about 1:4.8 and accuracy is 'god level'; based on a single replay example, no stats.
- **Source:** [Master Liquidity In Easy Way](https://www.youtube.com/watch?v=tusVNoLjnoM) [00:06]-[00:31], repeated [00:51]-[01:00]

### Buy at 'destiny' liquidity level, exit at prior breakdown level (visual only)
- **Style / TF:** intraday · unknown intraday
- **Indicators / concepts:** liquidity, price action, horizontal levels, base after sell-off, break of middle level
- **Setup:** Strong down-move into a horizontal level marked 'destiny' below the current price; a middle horizontal level and an upper horizontal level (where the sell-off accelerated) are marked.
- **Entry:** Long at the low of the base where price touches the 'destiny' line ('great entry').
- **Stop loss:** Not shown; a small red risk area sits just below the entry in the position box.
- **Target:** Upper horizontal line labelled 'best exit' (the level from which the sell-off accelerated); middle line break circled on the way up.
- **Filters:** None visible.
- **Testable:** False — How the 'destiny' level is chosen is not visible; could approximate with a prior swing low / liquidity pool, long on touch, target the origin of the last impulsive down-leg, but this is guesswork without audio.
- **Claimed:** None
- **Source:** [Price action and liquidity🔥 #trading #live #crypto #liquidity](https://www.youtube.com/watch?v=Z2y7HfK6Nb4&t=0s) [00:00]

### Swing-low sweep long to prior swing high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, liquidity sweep, swing low, range high/low
- **Setup:** Mark a prior swing low with a horizontal line (on the BTC 1m example, the 21:16 low). Price later trades back down to that line.
- **Entry:** Long after price dips below the marked swing-low line and comes back; entry level in the box sits around the line (exact trigger not shown).
- **Stop loss:** Just below the low of the sweep candle(s) (red part of the position box).
- **Target:** Prior swing high between the two lows (the 21:40 high); box shows risk/reward ratio 7.25.
- **Filters:** None visible.
- **Testable:** True — swing_low = pivot low (left/right N bars); when low < swing_low and close > swing_low within K bars -> long at close; SL = min(low of sweep) - buffer; TP = highest pivot high between swing_low and sweep. N, K and buffer are not shown and must be chosen.
- **Claimed:** Position tool shows 'Closed P&L 460.72', 'Risk/reward ratio 7.25' on one example; stop 63.51.
- **Source:** [The Simplest Way To Learn Liquidity😮](https://www.youtube.com/watch?v=Zwn-sQh2HlQ&t=55s) [00:55]

### Major liquidity selection by scale
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, major vs minor levels, clean move origin
- **Setup:** Mark liquidity where a big clean move started (e.g. 5 consecutive large green candles, ~350-400 pips), not inside choppy areas.
- **Entry:** No entry rule; level-selection rule only. Minor levels are valid only while price is in that area (for 10-20 pip targets); once price has moved far away, use the base/last extreme (major line). Prefer a level with no other liquidity between it and the current one (example: 85-pip clean gap = best level).
- **Stop loss:** Not stated
- **Target:** If price falls gradually it will target exactly the origin level of the clean move.
- **Filters:** Ignore choppy ('khichdi') zones; levels must come from clean moves.
- **Testable:** True — Find bars where N consecutive large same-colour candles start; mark the start price as major liquidity. Distance from current price decides whether minor (recent swing) or major levels are used. N, candle size and distance thresholds are not specified.
- **Claimed:** None
- **Source:** [Advanced Liquidity Concepts Explained With Real-Life Example](https://www.youtube.com/watch?v=6rIAFIOySJo&t=66s) [01:06]

### Green above red at liquidity = buyers entering
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, reaction vs action, candle colour change
- **Setup:** Price falls into and breaks a major liquidity level; while red candles continue there is no signal.
- **Entry:** As soon as the market starts making green candles above the last red candle near the liquidity line, liquidity is respected and buyers are in; market wants to go up.
- **Stop loss:** Not stated
- **Target:** Next liquidity above, chosen as the cleanest level with no intervening liquidity (85 pips in the example). Reaction could be 10-20 pips or 100-150 pips; if it turns into 'action' target the larger move.
- **Filters:** Reaction = level hit, bounce, then continue in original direction; action = level hit then price flies away. Both are tradable per speaker.
- **Testable:** True — When low pierces major support level and a later candle closes green above the prior red candle's high (interpretation of 'green above red'), go long; target = next untouched resistance level. Exact trigger wording is ambiguous.
- **Claimed:** None
- **Source:** [Advanced Liquidity Concepts Explained With Real-Life Example](https://www.youtube.com/watch?v=6rIAFIOySJo&t=200s) [03:20]

### Weak close at opposing liquidity invites reversal
- **Style / TF:** intraday · 
- **Indicators / concepts:** volume (mentioned, not used), liquidity, weak close, seller's area
- **Setup:** Price rallies into the seller's area (the liquidity line drawn earlier). When a seller withdraws, a single very large candle appears (~75 pips, largest of the move).
- **Entry:** At the opposing line, a strong buyer would break out with a push; a weak close there (small candle) invites sellers, who push price back down.
- **Stop loss:** Not stated
- **Target:** Lower liquidity (where the buyer re-enters).
- **Filters:** Small candles = active fight (can have high volume); a big candle = no opposition, moves with least effort.
- **Testable:** False — Partially codable: at resistance, if the touching candle's body is small and close is near/below the level, signal short to next support. 'Weak close' is not quantified.
- **Claimed:** None
- **Source:** [Advanced Liquidity Concepts Explained With Real-Life Example](https://www.youtube.com/watch?v=6rIAFIOySJo&t=722s) [12:02]

### Second touch of a level, dip below, wait for confirmation (visual only)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** liquidity, double touch of support, liquidity sweep, confirmation, fake breakout
- **Setup:** Price drops to a horizontal level, bounces, and returns to the same level a second time (circled on the board).
- **Entry:** Not stated on screen. Board shows price dipping below the level and an arrow marked 'conf' (confirmation) at the dip, after which one path rallies sharply.
- **Stop loss:** Not shown.
- **Target:** Not shown; drawn up-path goes well above the starting level.
- **Filters:** 'See 5 - 1 min' written under the level, suggesting checking 5-minute then 1-minute charts (unconfirmed without audio).
- **Testable:** False — Confirmation condition is undefined on screen and the board shows both an up and a down outcome; a level-sweep-and-reclaim rule could be approximated, but the trigger, stop and target are not given.
- **Claimed:** None
- **Source:** [Liquidity's Main Secret](https://www.youtube.com/watch?v=bcW06W_uGuw&t=26s) [00:26]

### Panic Point in Trend (PPT) - buy after stop-loss level break
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, stop-loss hunt, panic point, retracement, trend
- **Setup:** Market is in a trend, then retraces. Identify the last swing (peak) level that buyers who entered during the trend would use as their stop-loss.
- **Entry:** Buy side: enter when price comes below this line (breaks the trend buyers' stop-loss level), expecting the market to return to its trend and break the next high.
- **Stop loss:** Not stated.
- **Target:** Next high (market expected to break the next high). Not quantified.
- **Filters:** Must be in a prior trend with a retracement.
- **Testable:** True — In an uptrend (e.g. higher highs/lows), after a pullback mark the last swing low; when low < swing_low, go long; target = most recent swing high. Stop-loss undefined in video - must be chosen by tester.
- **Claimed:** None
- **Source:** [PPT (Panic Point in Trend) Strategy Explained With Real Market Examples #trading](https://www.youtube.com/watch?v=jjzJAXA6QSM&t=1s) [00:01]

### PPT as partial-exit level for counter-trend shorts
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, partial exit, road breakers
- **Setup:** A short has been taken against the prior trend, aiming for deeper levels below.
- **Entry:** Short already taken above (entry rule not given).
- **Stop loss:** Original stop (risk example $100); after half exit the risk is halved.
- **Target:** At the PPT liquidity level: exit half quantity (traders) or full quantity (scalpers). Example: 1:5 RR, $100 risk -> $500 target; book $250 by exiting half at PPT, remaining risk $50, so worst case still about +$200. Larger targets require tolerating retracements from these levels.
- **Filters:** Scalpers may also reverse and buy at this level.
- **Testable:** True — For a short position, when price reaches the prior trend's last swing low, close 50% (or 100% for scalp); hold rest to final target with original stop.
- **Claimed:** Liquidity-based exits let you book the full planned amount (e.g. full $500) rather than $300/$250, because you exit where others do not.
- **Source:** [PPT (Panic Point in Trend) Strategy Explained With Real Market Examples #trading](https://www.youtube.com/watch?v=jjzJAXA6QSM&t=94s) [01:34]

### Turn before lower liquidity = buy; touch = reaction only
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, action vs reaction
- **Setup:** Market has taken an upper liquidity and is falling toward a lower liquidity level.
- **Entry:** If price turns up before touching the lower liquidity, look to buy (aggressive). If it touches the lower liquidity, do not buy; expect a bounce then another fall.
- **Stop loss:** Not stated for this rule.
- **Target:** Not stated (implied upper levels).
- **Filters:** Requires marked upper and lower liquidity lines.
- **Testable:** True — After price exceeds a swing high then declines, define lower liquidity = prior swing low; if a bullish reversal (e.g. green candle) forms with low > lower liquidity, long; if low <= lower liquidity, skip longs.
- **Claimed:** None
- **Source:** [Never Trade Without Knowing This Liquidity Rule! #trading](https://www.youtube.com/watch?v=lz7WCjHUnCs&t=0s) [00:00]

### Candle-break entry at liquidity line
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, candle break entry
- **Setup:** Price at a marked liquidity line.
- **Entry:** Short: when a red candle forms at liquidity, enter on break of its low. Long: when a green candle forms under the liquidity level, enter (on it).
- **Stop loss:** Short: high of that red candle. Long: a line below the green candle.
- **Target:** Next liquidity line.
- **Filters:** Three liquidity lines in the gold example; only two possible short entries.
- **Testable:** True — At level L: short when bar is red and touches L, entry = break of its low, SL = its high, TP = next level below. Long mirror with green candle, SL = its low, TP = next level above.
- **Claimed:** Gold example 1:7 RR.
- **Source:** [Never Trade Without Knowing This Liquidity Rule! #trading](https://www.youtube.com/watch?v=lz7WCjHUnCs&t=140s) [02:20]

### Repeated-touch level weakens, trade the break
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, multiple touches, resistance weakening, breakout
- **Setup:** A horizontal high/resistance that price has touched several times (white line on chart); title says each touch weakens the liquidity at that level.
- **Entry:** Visible only: a long position tool is placed below the level inside the range; the sketch shows price breaking up through the level after repeated touches. Exact trigger not visible.
- **Stop loss:** Long-position tool shows a red stop zone below entry; on-screen label reads 'Stop: 1.41' at [00:00]. Rule for placement not stated.
- **Target:** Green target zone of the long-position tool sits above the repeatedly touched level; on-screen risk/reward label is partly legible (about 6.25). Rule not stated.
- **Filters:** None visible.
- **Testable:** False — Untestable as shown: entry trigger and stop rule are not stated. A candidate hypothesis would count touches of a horizontal high within tolerance and test breakout probability vs touch count, but this is not stated by the speaker.
- **Claimed:** None
- **Source:** [Every Touch Makes Liquidity Weaker](https://www.youtube.com/watch?v=rKg6moOqBhg&t=21s) [00:21]

### Green candle near liquidity without touching = opposite liquidity
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, rejection before level, direction change
- **Setup:** Market falling sharply toward a nearby lower liquidity level (e.g. 4 consecutive and increasingly large red candles); logically no green candle should form before the level is touched.
- **Entry:** If a green candle closes near the liquidity level without touching it, the market does not want that liquidity and will go for the opposite (upper) liquidity; direction changes. Buyers should not step in before the level is reached.
- **Stop loss:** Not stated
- **Target:** Opposite liquidity level. Speaker mentions a ~220-point move to the yellow line that he chose not to give as a target.
- **Filters:** Key condition stated as 'without breaking this line' (the line itself is shown only on chart).
- **Testable:** True — Define liquidity levels as untouched swing highs/lows. When price is within X points of the lower level after N consecutive red candles and a candle closes green with low > level, signal long toward the nearest untouched upper level. X and N are not given.
- **Claimed:** Speaker estimates 70-90% chance the yellow line would be touched before the green candle appeared; no backtest figures.
- **Source:** [Deep Candle Psychology | Explained With Real Examples](https://www.youtube.com/watch?v=RMVZzhA9_fU&t=435s) [07:15]

### Liquidity taken first decides the winner
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity, virgin area levels, buyer vs seller fight
- **Setup:** A big sell level above and a buyer level below; both sides fighting in between. Levels are created from virgin areas.
- **Entry:** Whichever liquidity the market touches first decides the winner. If the upper liquidity is taken first, the market will then try to touch the lower liquidity (and vice versa).
- **Stop loss:** Not stated
- **Target:** The other (pending) liquidity level.
- **Filters:** Corrected at [10:51]: liquidity-to-liquidity moves happen mostly when the market is sideways and wants to flush both parties. In a trending market, if one liquidity is touched it will mostly not take support at the other; a new trend forms instead.
- **Testable:** False — Contradictory between [07:41] and [10:51]; a regime filter (sideways vs trending) would be required and is not defined.
- **Claimed:** None
- **Source:** [Deep Candle Psychology | Explained With Real Examples](https://www.youtube.com/watch?v=RMVZzhA9_fU&t=522s) [08:42]

### Long from swept low to prior high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, sweep of lows, prior high as target, re-entry
- **Setup:** Price trades down into an area of prior lows marked by a horizontal line (~21:15-21:30).
- **Entry:** Long near the lows (box left edge ~21:15); the stop area is labelled 'REENTRY', suggesting a re-entry after an earlier attempt. Exact trigger not shown.
- **Stop loss:** Below the lows (red zone of the box).
- **Target:** Prior high line from earlier in the session (~4,882-4,883).
- **Filters:** None visible.
- **Testable:** False — Entry trigger not shown. Approximation: pivot-low sweep (low < prior pivot low, close back above) -> long, SL below sweep low, TP at prior session pivot high.
- **Claimed:** Position tool: Closed P&L 17.10, RR 4.65 (one example).
- **Source:** [Master Liquidity Easy Way](https://www.youtube.com/watch?v=sOTpWhWCVr4&t=8s) [00:08]

### V-recovery that skips liquidity -> buy expecting liquidity break
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** liquidity, V-shaped recovery, winning vs losing buyer, inter-market confirmation (ETH/BTC), sharp breakdown
- **Setup:** After a negative trend, market makes a V-shaped recovery back toward a prior level, then falls without taking the liquidity at that level. Speaker interprets this as buyers stepping back to gather fuel to break the liquidity. Mark all liquidity levels on 1m and 5m with single lines (never zones). Look for symptoms: largest green buying candle of the whole fall. Check pair (ETH) for levels and liquidity being taken.
- **Entry:** After a sharp breakdown in BTC near the marked level, entry at the bottom (exact trigger not specified; BTC held 4 candles at one place).
- **Stop loss:** Not stated.
- **Target:** The untaken liquidity above (the level the V-recovery failed to take). First liquidity example gave 1:1.7.
- **Filters:** Confirm with Ethereum levels; 'losing buyer' (retracement buyer) never takes liquidity, only 'winning buyer' does.
- **Testable:** False — Partially codable: detect V-recovery (sharp rally after downtrend) that stops below prior swing high, plus largest green candle in the downtrend; but entry trigger and cross-asset judgment are discretionary.
- **Claimed:** First liquidity gave about 1:1.7 move.
- **Source:** [Master Chart Reading | Understand Buyer & Seller Psychology #trading](https://www.youtube.com/watch?v=SR8llZ-JQmo&t=0s) [00:00]

### Trend pullback to liquidity line + one green candle
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity, trend continuation, retest of level, swing high target
- **Setup:** Trend/direction is clear (example: strong up-leg in gold after a re-entry from the lows). A horizontal 'liquidity' line (yellow line) is drawn at the level from which the last up-leg started / a prior pullback low.
- **Entry:** Price pulls back, touches the liquidity line and leaves it; when a small green candle forms on the liquidity line, buy.
- **Stop loss:** A '1-minute stop loss' (tight stop). On screen the stop is just below the liquidity line / green candle low: 1.73 points (0.035%).
- **Target:** Swing high. Stated risk-reward 1:4.82 (on-screen target 8.34 points, 0.171%).
- **Filters:** Only when the trend is clear ('father-level trend behind you').
- **Testable:** True — trend_up (e.g. higher highs/lows or close > close[N]); level = low of the bar that started the last impulse leg or last pullback low; signal when low <= level*(1+tol) and close > open (green) and close > level; entry next open; SL = min(low, level) - small buffer; TP = most recent swing high; expect RR ~4-5 when stop is tight.
- **Claimed:** Speaker claims 'god level' accuracy and 'god level' risk-reward; example RR 1:4.82.
- **Source:** [Liquidity Sikh Lo Guys!](https://www.youtube.com/watch?v=UK6IBnhRUek&t=12s) [00:12]

## Order Block (21)
### Gold order-block long confirmed with COMEX volume footprint
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Volume footprint (ATR 14, buy and sell), Delta / total volume per bar, Volume histogram, order block, COMEX futures volume as confirmation for spot gold, tight stop high risk-reward
- **Setup:** Price trades above a marked bullish order block (grey 'OB' zone) on spot gold; a purple zone above the OB is drawn; COMEX GC1! 5m footprint is checked for buy/sell volume and delta at the level.
- **Entry:** Long entry drawn inside/at the top of the purple zone above the OB (visual only; exact trigger not stated on screen).
- **Stop loss:** Very tight stop just below the entry zone (position tool shows stop about 0.07% away).
- **Target:** Target about 0.73% above entry; position tool label shows risk/reward ratio around 10.
- **Filters:** Use COMEX gold futures footprint/delta data alongside the spot XAUUSD chart (caption 'comex data').
- **Testable:** False — Not testable from OHLCV alone: order-block zone drawing is discretionary and footprint (bid/ask volume, delta) data is not part of OHLCV; exact entry trigger is only in audio.
- **Claimed:** Chart shows price spiking through the target in one move (single trade example, 01 May 2026).
- **Source:** [#trading live with comex data](https://www.youtube.com/watch?v=0Sbd6dxApho) [00:07]-[00:30]

### Order block (FVG-backed) in discount
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** Fibonacci 50% (premium/discount), order block, fair value gap, premium and discount
- **Setup:** Order block = candle 1 of a three-candle FVG (speaker focuses only on OBs that come with an FVG). Range high/low marked; buy only in the discount half (below 50%) of the range, sell only in premium.
- **Entry:** Buy when price returns into a bullish OB located in the discount zone. Advanced: within the OB, the high-quality entry is its discount half (below OB 50%); let price test or sweep that lower half.
- **Stop loss:** Not explicitly stated (below OB implied).
- **Target:** Not stated numerically.
- **Filters:** If the OB forms in premium, avoid the trade or cut risk. Premium trades: skip them deliberately.
- **Testable:** True — ob = candle[i-2] when FVG forms at i; require ob_mid < (range_high+range_low)/2 for longs; limit buy at ob 50%; stop below ob low.
- **Claimed:** Premium trades would only be missed 1-2 out of 10 times.
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=1411s) [23:31]

### Gold order-block bounce with strong green confirmation candle
- **Style / TF:** intraday · unknown intraday (chart timeframe not legible)
- **Indicators / concepts:** order block, liquidity area, confirmation candle, two targets
- **Setup:** Price declines back into a previously marked bullish order block (base of the earlier strong up-move); a 'Liquidity Area' dotted line marks the top of the zone.
- **Entry:** Buy after a 'STRONG GREEN CANDLE' forms inside/at the order block ('ENTRY ACTIVATED' at that candle's close).
- **Stop loss:** Below the order block (red risk box extends below the zone low).
- **Target:** Target 1 at intermediate swing level, Target 2 near prior swing high; reward box visibly about 2-3x the risk box.
- **Filters:** None visible.
- **Testable:** True — Define OB = range of last bearish candle before an impulsive rally (e.g. rally > k*ATR). When later price trades into OB and a bullish candle with body > m*ATR closes inside/above OB -> long at close; SL = OB low - buffer; TP1 = mid swing, TP2 = prior swing high. Parameters k, m are not stated and must be chosen.
- **Claimed:** Chart labelled 'ALL TARGETS SMASHED'; single example only.
- **Source:** [#trading Gold with Market Genius App signals](https://www.youtube.com/watch?v=a_QX2BRDBN0) [00:25]-[01:17]

### Daily order-block + trendline confluence long after liquidity sweep
- **Style / TF:** swing · 1d, 4h
- **Indicators / concepts:** trendline, horizontal support/level, order block, trendline confluence, double bottom, liquidity sweep of recent lows/levels, all-time-high breakout, trailing stop
- **Setup:** On the daily timeframe, price sits at a bullish order block that coincides with an ascending trendline (confluence). On the 4h a double-bottom forms over the same zone. Context is an uptrend near/at all-time highs.
- **Entry:** Long entry 'activated after a sweep of recent levels' (price dips below a recent low/level to grab liquidity, then reclaims) at the daily order-block / trendline confluence; shown fill ~4206.2 on XAUUSD
- **Stop loss:** Below the order block / swept low (implied by the red zone of the TradingView long position tool; exact value not legible)
- **Target:** Ride the move toward and beyond the prior all-time high with a trailing exit ('Trailing Exit Done'); shown exit ~4323.7 for +2.79%
- **Filters:** Multi-timeframe confluence required (daily OB+trendline AND 4h double bottom); trade taken in the direction of the prevailing uptrend
- **Testable:** True — Approximate: define daily bullish order block (last down candle before a strong up move). Require an up trendline through recent swing lows passing through that zone. On 4h detect double bottom near the zone. Trigger long when price wicks below the most recent swing low (liquidity sweep) then closes back above it while inside the OB. Stop below the swept low; trail stop under swing lows (e.g., prior candle low or a short EMA) until stopped. Order-block identification and 'sweep' are discretionary, so results will be sensitive to the exact definitions.
- **Claimed:** Single example trade shown: XAUUSD buy 0.38 lot, 4206.248 -> 4323.651, +2.79% (+117403 points), profit 4,461.32, held ~6 days (2025.12.09 to 2025.12.15)
- **Source:** [#trading Small Capital](https://www.youtube.com/watch?v=cSul_y7-dTk) [00:24]-[01:14]

### BTC FVG pullback - entry on new high (as shown)
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** order block, fair value gap, breakout of pullback high
- **Setup:** Chart labelled 'Important Order Block on 1hr TF' drawn as a zone overhead; on the trade chart a strong green impulse candle leaves an FVG, followed by two small red pullback candles.
- **Entry:** 'Entry on New High' - buy when price breaks above the high of the pullback/impulse (blue line).
- **Stop loss:** Red risk box below entry, extending under the FVG zone (exact level not legible).
- **Target:** Green box above; 'Target 1 Hit' line then 'All Targets Smashed'. Box proportions suggest reward larger than risk; exact RR not legible.
- **Filters:** Not shown; relation between the 1h order block and the long entry is not explained in frames.
- **Testable:** True — Bullish FVG: low[i] > high[i-2]. After FVG, wait for 1-3 bearish pullback candles; place buy-stop at max(high) of impulse/pullback; SL below FVG low (high[i-2]); TP at fixed multiple of risk (RR not stated, must be chosen).
- **Claimed:** Closed trades shown: BTC +2,241.71 USD (2.58 lot @78,593.97) and +1,711.65 USD (4.19 lot @78,285.41); 'Today +3,953.36 USD'; 'Yesterday +12,900.99 USD' on XAUUSD buys.
- **Source:** [Crypto & gold #trading 🔥](https://www.youtube.com/watch?v=i7cBC_iWbXM) [00:35]-[00:53]

### Higher-timeframe order block at swing extreme with 5m FVG refinement
- **Style / TF:** intraday · 5m, 15m, 1h
- **Indicators / concepts:** order block, fair value gap, liquidity sweep, position sizing via risk calculator
- **Setup:** Move one timeframe up from your trading timeframe (5m trader -> 15m; 15m trader -> 1h). Mark only order blocks at the top-most and bottom-most of a swing (an OB with an unfilled FVG; an OB whose high was swept is preferred). Never use 5m order blocks.
- **Entry:** Short at the top OB after price breaks out above / sweeps and returns. If the resulting stop is too large, drop to 5m, find a fair value gap, and short when price respects the FVG (e.g. a red candle rejecting it).
- **Stop loss:** Above the order block level (example ~$21); with the 5m FVG refinement, SL at the FVG high (~$2).
- **Target:** RR 1:2 mentioned as desired; reduce quantity to keep risk constant if SL is large.
- **Filters:** Avoid trading late at night.
- **Testable:** False — Order block/FVG identification and 'top/bottom of swing' selection were shown on chart; could be approximated with swing pivots + 3-candle FVG detection, but rules are discretionary.
- **Claimed:** FVG-respect refinement works about 5-7 times out of 10; ~3 times price falls straight without retest. Trading only 15m+ could raise his win rate from 6/10 to 7/10.
- **Source:** [How to Use Liquidity in Trading? || Masterclass](https://www.youtube.com/watch?v=IOBoaM71MUA) [20:23]-[24:28]

### 15m order block + 1m FVG reaction long with stop tightening at 50%
- **Style / TF:** intraday · 15m, 1m
- **Indicators / concepts:** order block, fair value gap, multi-timeframe
- **Setup:** Gold climbing in a stair-step uptrend. Mark a 15m order block, then a 1m FVG inside/near it.
- **Entry:** Buy on 1m once price reacts from the FVG/OB.
- **Stop loss:** Initial below zone; reduce stop once price has covered 50% of the distance to target.
- **Target:** Pre-set target (hit after nearly reaching 95-97% earlier).
- **Filters:** None
- **Testable:** True — 15m bull OB zone; on 1m, bull FVG within zone; long on bullish close after touch; when price >= entry + 0.5*(target-entry) move stop up.
- **Claimed:** ~$4500 on this trade.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=731s) [12:11]

### 15m order block + doji/evening star rejection short
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** order block, doji, evening star, rejection
- **Setup:** Price returns to a bearish order block on 15m and forms a doji, then a red candle (evening star).
- **Entry:** Sell after the evening star completes.
- **Stop loss:** Above the order block/pattern; example stopped out before target was hit.
- **Target:** Not specified.
- **Filters:** Lesson stated: either refine on 5m and sell at the 15m doji (earlier entry), or use a wider stop (at the cost of RR).
- **Testable:** True — 15m bearish OB; at OB, doji then bearish close below doji low -> short; SL above OB high + buffer; compare with 5m early entry variant.
- **Claimed:** Example lost; market later reached target.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc&t=306s) [05:06]

### 30m order block + 15m double bottom long with pyramiding (gold)
- **Style / TF:** intraday · 30m, 15m
- **Indicators / concepts:** order block, double bottom, pyramiding, risk-free (breakeven) after first target, partial profit at first target
- **Setup:** A bullish order block (demand zone) is marked on the 30-minute chart at the base of an earlier rally. Price falls back to just above that zone and forms a double bottom on the 15-minute chart (two lows at the same level, marked with a horizontal line).
- **Entry:** As drawn: buy after the second low holds and a green 15-minute candle closes up from the double-bottom level (label 'Entry Activated'). A second, larger position is added when price dips back to the double-bottom / entry area and recovers (label 'Quantity Added'); the add is at a slightly lower price than the first entry.
- **Stop loss:** As drawn: below the double-bottom lows, at the lower edge of the red zone of the long-position tool, just above / at the top of the 30-minute order block. The added position uses the same stop level.
- **Target:** As drawn: one shared target at the top of the long-position tool, several times the stop distance (exact ratio not readable). Telegram posts show a first target at 70+ pips (beginners book profit, others move the trade to risk free) and a final target where everyone books profit. Realised moves were about 16.2 and 20.1 USD per ounce.
- **Filters:** Not visible. The Telegram calls were posted between 9:28 AM and 11:45 AM phone time on a Monday; the chart time axis shows the entry around 10:30-11:00 and the add around 11:30 (chart time zone not shown).
- **Testable:** True — On 30m: mark demand zone = range of the last bearish candle before a strong up-move that broke a prior swing high. On 15m: when price returns to within a small distance above the zone, detect two swing lows within a tolerance of each other; enter long on the close of the first bullish candle after the second low; stop = below the double-bottom low (buffer); optionally add a second position if price retests the entry / double-bottom level without hitting the stop; move stop to entry after a first target (about 70 pips shown); final target = fixed multiple of risk. Zone definition, tolerance, buffer and RR multiple are not shown on screen and must be chosen.
- **Claimed:** Single trade shown: +970.56 (0.6 lot) and +2,251.43 (1.12 lot) on XAUUSD; Telegram post reports 70+ pips at first target and final target hit. No win-rate claim visible.
- **Source:** [Gold #trading Monday](https://www.youtube.com/watch?v=Ln51de2cZh4&t=9s) [00:09]

### BTC order-block bounce then breakout above strong resistance on a super bullish candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** order block, strong resistance area, breakout, super bullish candle, buy on new high, partial profit booking, risk-free trade (move SL)
- **Setup:** Price drops into a marked Order Block (demand zone) and holds; it then rallies back up to a horizontal 'Strong Resistance Area' formed by earlier price.
- **Entry:** A 'Super Bullish Candle' (one large green candle) closes through the resistance area; buy when price makes a new high above it ('Buy on new high' / 'Entry Activated' at the line just above the big candle).
- **Stop loss:** Initial stop in the pink zone below entry (inside the super bullish candle body); later tightened 'below the line'; after Target 1 the trade is made risk-free.
- **Target:** Target 1 and Target 2 drawn above entry; reward zone visibly larger than risk zone (roughly 2-3x). Book partial at Target 1 ('beginners can book profits here'), remainder at Target 2.
- **Filters:** None stated on screen.
- **Testable:** True — Approximation: resistance = highest high of prior N bars (or swing-high cluster); support zone = last down-candle base before prior impulse. Trigger when a bar closes above resistance with range > k*ATR(14) and body > 70% of range; entry = break of that bar's high on next bars; SL = bar midpoint or low; T1 = entry + 1R, T2 = entry + 2.5R; after T1 move SL to entry. Order block / resistance drawing is discretionary on the video, so zone definitions are assumptions.
- **Claimed:** Single example shown: all targets hit; broker position BTCUSD buy 12.34 at 64,897.00 -> 65,422.50, profit 6,484.62 (2026-08-19 15:45:12 to 17:17:38).
- **Source:** [#trading BTC 🔥 from France](https://www.youtube.com/watch?v=OuGjKeDaGQ4) [01:05]-[01:57]

### Bullish order block (O.B+) retest
- **Style / TF:** intraday · 
- **Indicators / concepts:** order block, fair value gap, displacement candle
- **Setup:** Three-candle pattern: candle 1 small bullish, candle 2 large bullish displacement, candle 3 small bearish whose low remains above candle 1's high (gap between candle 1 high and candle 3 low). Candle 1's range (high to low) is marked as the bullish order block O.B+.
- **Entry:** Sketch shows price later returning down into the O.B+ zone (touching candle 1 high line and dipping toward its low) and then rallying; entry at the zone is implied, exact trigger not shown.
- **Stop loss:** Not shown (zone low line drawn under candle 1, which may be the reference).
- **Target:** Not shown; sketch shows a strong move up after the bounce.
- **Filters:** Caption says order block is better than fair value gap; no other filters visible.
- **Testable:** True — Bullish OB at bar i-2 if close[i-2]>open[i-2], range of bar i-1 is large (e.g. > k*ATR) and bullish, and low[i] > high[i-2] (FVG). Zone = [low[i-2], high[i-2]]. Later, when low <= zone_high and close >= zone_low -> long. Stop/target must be assumed (e.g. stop below zone_low, fixed R:R) since not shown.
- **Claimed:** None
- **Source:** [What is an Order Block? #forex #trading](https://www.youtube.com/watch?v=PtloOrPMD-Y) [00:07]-[00:40]

### Retest of impulse-base zone (order block / FVG) long, gold 5m
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** order block, fair value gap, impulse move, retest, sniper entry
- **Setup:** A strong impulsive bullish leg (gold rose about 130 points in a few 5m candles). Mark a zone at the base of the impulse leg, where the rally started (about 4,537-4,548 in the example), not over the later consolidation.
- **Entry:** Long when price comes back into the zone and reacts (the example entry is about 4,548.6, at the top of the zone after a wick into it). Whether he enters on the touch or waits for a confirmation candle is not visible.
- **Stop loss:** Just below the zone low (about 4,537.3; 0.249%, about 11.3 points).
- **Target:** RR boxes shown at about 1.8R (4,569) and about 4R (4,593.7, RR 3.99). Price reached the 4R target.
- **Filters:** None visible. The retest happened many hours (about 10 h) after the impulse.
- **Testable:** True — Detect an impulse: N consecutive bullish 5m bars with range > k*ATR. Zone = high/low of the last bars before or at the start of the impulse (or the FVG between bar1.high and bar3.low). Enter long on the first later touch of the zone top; stop = zone low minus a buffer; target = 2R-4R. How the zone is defined (OB vs FVG) must be confirmed from the audio.
- **Claimed:** Overlay '$67000' at the start (context unclear, probably a profit claim). One example trade at 3.99 RR shown as reaching target.
- **Source:** [FVG or Order Block? The Truth Traders Need to Know! #trading](https://www.youtube.com/watch?v=R_9sMl4crLU) [00:12]-[01:09]

### Breakout long from a base above bullish order block after a sell-off (gold)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** order block, round number, base / multiple lows, stop-loss liquidity below base, range breakout, gap (fair value gap) re-tap, sniper entry
- **Setup:** Sharp intraday sell-off into a marked bullish order-block zone (about 5,100 on the chart) sitting above a round number (about 5,000). Price prints a base of three lows above the zone and a small range with a clear high. Captions indicate that going long inside the range is not safe yet.
- **Entry:** Long 'at the breakout' of the small range high above the base (caption 'We can try a long - At the breakout'); captions also mention the breakout left a gap and that a re-tap of it can be used. Position tool placed at about 5,213.
- **Stop loss:** Below the breakout/base area. While planning, the tool showed a stop about 41 points (0.79%) below entry; the final tool shows a stop of about 7.3 points (0.141%) below entry.
- **Target:** Position tool target about 81.7 points (1.568%) above entry, risk/reward shown 11.53; caption says about 450 pips were held. Earlier sketch projected a move toward about 5,400 (red line near 5,447 above).
- **Filters:** Wait for the breakout candle rather than buying inside the range; trade taken around 21:20-21:50 IST (UTC+5:30 clock on chart).
- **Testable:** True — after drop >= X% within N 1m bars: track lows; if >=3 swing lows within tolerance (base) and range_high = max(high since first low); if close > range_high: buy; sl = base_low - buffer (or breakout candle low); tp = entry + k*risk (k up to ~11 shown) or prior supply level; optional: limit buy on re-tap of the breakout gap (low[i] > high[i-2]).
- **Claimed:** Overlay: '$33,000+ booked live on YouTube', 'Sirf 8 lot liya'; phone shows Profit about 33,388 and balance about 48,137 (deposit about 14,749).
- **Source:** [What a successful YouTube Live with 28,000+ people watching #trading](https://www.youtube.com/watch?v=TcowdiAR11o) [00:15]-[01:00]

### 1H order block second-touch sell (gold)
- **Style / TF:** intraday · 1h, lower timeframe for execution (unclear)
- **Indicators / concepts:** order block, supply zone, second touch / retest, prior high
- **Setup:** Market made a high, dropped, and is now rallying back up; a 1-hour order block (supply zone) is marked above at the prior high area. Price has tapped the zone once already.
- **Entry:** Sell on the second test of the 1-hour order block (presenter says he always prefers the second touch over the first).
- **Stop loss:** Above the order block / supply zone (red box of the position tool sits above the zone).
- **Target:** Lower target shown on position tool; risk/reward ratio ~2.73-2.93 displayed; trade captured roughly 80-90 pips.
- **Filters:** Higher-timeframe (1h) zone; if the high is broken the idea is invalid (caption 'agar ye high todta to ... jaayega').
- **Testable:** False — Partially codable: define 1h supply zone as last up candle(s) before a sharp drop from a swing high; count touches; on second touch, enter short with SL above zone high and TP = entry - 2.7*risk. Zone drawing was discretionary/visual, so not reliably reproducible from frames.
- **Claimed:** Position closed at about +$6,479 profit (caption '$6,400'); captions mention 80 and 90 pips.
- **Source:** [Holding Till Target Is the Real Trading Skill 📊](https://www.youtube.com/watch?v=ud7b3VK0aZ0) [00:08]-[00:45]

### Head-and-shoulders / order block sell bias (contestant plan)
- **Style / TF:** intraday · 1h, 4h, 1d
- **Indicators / concepts:** order block, head and shoulders, retest, engulfing, trap
- **Setup:** Previous day's 1h order block; 4h head-and-shoulders forming; price sitting at a sell order block.
- **Entry:** Sell only if the order block breaks, not directly: on the retest or on the opening candle after seeing some reaction.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Top-down: daily candle engulfed prior move, read as a trap pointing lower.
- **Testable:** False — Pattern and zones were visual; no quantitative definitions given.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 3 || Booming Bulls](https://www.youtube.com/watch?v=UjAUyTUgG-I&t=368s) [06:08]

### Gold previous-day-low sweep long (Plan B)
- **Style / TF:** intraday · 4h
- **Indicators / concepts:** order block, liquidity sweep, previous day low, bullish momentum
- **Setup:** Gold has respected a 4H order block and shows bullish momentum; bias is bullish for Thursday/Friday.
- **Entry:** If price makes a deeper pullback and sweeps the previous day low, look for a small-risk high-reward long setup (exact trigger not shown).
- **Stop loss:** Not shown (described only as 'small risk').
- **Target:** Not shown (described only as 'high reward'); actual trades closed at 4608.69.
- **Filters:** Bullish higher-timeframe bias from 4H order block reaction.
- **Testable:** True — Daily bias filter (e.g. price above a prior 4H bullish OB zone - discretionary); on intraday bars, if low < previous_day_low and close > previous_day_low -> long; stop/target must be assumed since not shown.
- **Claimed:** Friday 1 May 2026: six XAUUSD buys totalling +222,430 (captioned '2 Crore Profit') after -103,153 over Mon-Thu.
- **Source:** [How I Recovered All Losses & Made ₹2 Crore Profit! #trading](https://www.youtube.com/watch?v=Wfo9slU8WtM&t=58s) [00:58]

### Gold long after rebound from breakout-base zone, hold to SL or target
- **Style / TF:** intraday · 
- **Indicators / concepts:** horizontal zone box, long position tool, order block, breakout, retest of zone, fixed SL/target bracket
- **Setup:** Gold makes an impulsive rally out of a range; a horizontal zone is marked at the base of the breakout; price pulls back toward that zone and rebounds.
- **Entry:** Long on gold (position box drawn after the rebound from the zone); exact trigger not visible.
- **Stop loss:** Pink stop area just below the entry box; exact rule not shown.
- **Target:** Teal target area above; rule not shown. Notes say the trade is not closed in between, only at SL or target.
- **Filters:** None
- **Testable:** False — Only one annotated chart; zone construction, entry trigger and SL/target sizing are not specified, so not codable from frames.
- **Claimed:** None
- **Source:** [SMC EXPOSED 😱 #trading #stockmarket](https://www.youtube.com/watch?v=wnj7J3ovcoQ) [00:00]-[00:37]

### Order block + Fib 78.6% + value area low reversal zone
- **Style / TF:** swing · 1d, 4h, 5m
- **Indicators / concepts:** Fibonacci 78.6%, fixed range volume profile (VAL, VAH, POC), order block, golden zone, value area, confluence
- **Setup:** Higher timeframe: market broke out of a long consolidation, formed an order block and made a move; now pulling back below the Fib golden zone. Draw fixed range volume profile from the consolidation.
- **Entry:** Expect reversal where Fib 78.6% coincides with value area low and order block (gold ~4120 COMEX). Entry trigger not specified beyond reversal at zone.
- **Stop loss:** Not stated (zone considered maximum downside).
- **Target:** Upside levels: 4100 round number, 4122, break of 4163 (order block high), then NFP high 4258.
- **Filters:** General observation stated: market usually falls from above value area high, comes to POC, then reverses or breaks down.
- **Testable:** True — Compute swing range Fib 78.6% and volume profile VAL over consolidation window; flag long zone when |fib786 - VAL| small and price enters zone; requires defining consolidation window (not specified).
- **Claimed:** None
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28) [00:00]-[02:01]

### Support order block reacted thrice + MA, buy on BOS at open candle (failed)
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** moving average (unspecified), order block, support, break of structure
- **Setup:** Gold 1h at a support order block that has reacted three times; moving average applied.
- **Entry:** Buy on break of structure; he bought on the open candle.
- **Stop loss:** Hit.
- **Target:** Not stated.
- **Filters:** None.
- **Testable:** False — MA length and zone not specified.
- **Claimed:** Stop loss hit.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28&t=487s) [08:07]

### BTC long from multiple-times-tested 1H order block with 15m entry, 1:4 RR
- **Style / TF:** intraday · 1h, 15m
- **Indicators / concepts:** order block, multiple retests of a horizontal level, multi-timeframe entry, breakeven stop, fixed 1:4 risk-reward
- **Setup:** On the 1-hour chart price falls back to a horizontal level (blue line) that has been tested several times; the latest touch is circled and annotated as a multiple-time-tested OB on the 1H timeframe.
- **Entry:** Drop to the 15-minute chart: price bases above a green zone at the lows, then pushes up through the top of the small range; a long position tool is placed there with the note 'Entry activated on 15 mins timeframe'. Exact trigger candle is not defined on screen.
- **Stop loss:** Red box of the position tool below entry, above/around the green base zone. Second trade statement shows stop at 101,196.60 for an entry of 102,500.89 (about 1,304 points, about 1.27%).
- **Target:** Teal box about four times the stop distance; third chart is labelled '1:4 Target Hit'.
- **Filters:** None visible.
- **Testable:** False — Entry trigger and OB definition are not spelled out on screen, so not directly codable. Approximate proxy: on 1h, find a horizontal level with >= 3 swing-low touches within a tolerance; when price retests it, on 15m buy on close above the high of the post-retest consolidation; stop below the retest low; target = entry + 4 x risk; move stop to entry once in profit.
- **Claimed:** Statement screenshots: trade 1 +12.40 USD (breakeven stop); trade 2 +20,535.70 USD on 10 lots; caption claims '20 Lakhs ++'; chart claims 1:4 target hit.
- **Source:** [BTC #trading](https://www.youtube.com/watch?v=WXVaxLJIsEw) [00:25]-[00:56]

### Breaker block retest (ICT) - 1m
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** order block, breaker block, breakout and retest, liquidity sweep
- **Setup:** Mark an order block. When an order block is broken it becomes a breaker block. Sideways range then breakout with a big candle.
- **Entry:** Trade the retest of the breaker block in the direction of the break (buy at its support after bullish break; sell at retest after bearish break). Optional confirmation: wait for a confirmation candle and enter when price breaks its high (for buys). In the gold short example he sold on the open candle at the retest.
- **Stop loss:** Not stated precisely (beyond the block).
- **Target:** Not quantified; quick target hit in first example; he usually books rather than holds when giving trades on Telegram.
- **Filters:** Candle should be good at the support; same setup lost on another occasion — judge by win rate over many trades.
- **Testable:** True — Identify order block (last opposite candle before impulse); when price closes beyond the OB in the opposite direction mark breaker; on retest of breaker zone and break of confirmation candle high/low enter; SL beyond breaker; TP fixed R.
- **Claimed:** Example wins (~60,000 across two brokers on a live gold trade; ~$10k-ish on breaker short) and one loss on identical setup.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=ZCioXqVCP9c) [01:01]-[03:03], [07:08]

## Supply Zone (13)
### Long into overhead supply zone as magnet (gold)
- **Style / TF:** scalping · 1m, 5m
- **Indicators / concepts:** rising trendline, supply zone, magnet / liquidity draw, trendline support
- **Setup:** Identify a strong supply zone above price (prior consolidation before a sharp drop, $3993-$4000). Price has bottomed and is making higher lows along a rising trendline below that zone.
- **Entry:** Buy after a bullish push off the trendline / breakout above the minor high (dashed line) below the zone; exact trigger not stated in text.
- **Stop loss:** Below recent minor low; shown as about 0.13% (about 5 points on gold).
- **Target:** Lower edge of the supply zone (about 0.28%, about 11 points); RR 2.18 shown. Supply zone itself later considered for a sell.
- **Filters:** Telegram post calls retail risk 'limited' and stresses keeping SL; post marked breakeven after move.
- **Testable:** False — Supply zone and trendline are discretionary; approximation: zone = base range before a large bearish displacement; long when close breaks above last swing high with higher-low structure, SL below last swing low, TP at zone low. Needs zone-detection logic.
- **Claimed:** Single trade: buy 10 lots XAUUSD 3984.05 -> 3995.43, profit 11,380; caption claims '10 Lakhs ++'.
- **Source:** [#trading Gold Intraday !!](https://www.youtube.com/watch?v=AXzzERWrjzo) [00:20]-[01:52]

### Supply zone retest rejection short (gold 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** supply zone, prior swing high, rejection candle, breakdown, risk-reward
- **Setup:** Mark a zone (box) around a prior sharp spike high on the intraday chart; wait for price to rally back up into that zone.
- **Entry:** Short when price touches the zone and shows a rejection (bearish candle off the zone); entry box placed at the lower edge of the zone. Caption also refers to adding to the position where the level 'inverted'.
- **Stop loss:** Above the zone; position tool shows stop of 5.0 points (0.124%).
- **Target:** Downside target well below entry; tool shows risk/reward ratio 7.08. Trade was held through a breakdown below a white line and exited manually.
- **Filters:** None stated visually.
- **Testable:** True — Approximation: zone = [high_of_prior_swing_spike - k*ATR, prior_swing_high]; when price re-enters zone and the bar closes bearish (close < open and close < zone_low or upper wick into zone), sell at close; stop = zone_high + buffer (~0.12%); target = entry - 7*risk. Zone drawing is discretionary so the definition must be parameterised.
- **Claimed:** Headline claims $40,000+ booked live; P&L panel peaks around +85,188 and final shown around +68,100 / '40 thousand dollar'.
- **Source:** [Booked $40,000+ Live on YouTube ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=d8qF39K7h14) [00:13]-[00:35]

### Zone rejection / breakout with two targets (Nifty, Cholamandalam)
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** supply zone, demand zone, zone breakout, rounding bottom, two-target exit
- **Setup:** A horizontal purple zone is marked from prior price reaction. Nifty (24 Feb, 5m): price trades below the zone. Cholamandalam (24 Feb, 15m): rounding-bottom shapes highlighted before price rallies into the zone.
- **Entry:** Visual only: Nifty short placed at the open below the zone; Cholamandalam long placed as price closes above the purple zone.
- **Stop loss:** Visual only: stop box beyond the zone (above for Nifty short, below the zone for Cholamandalam long).
- **Target:** Target 1 and Target 2 drawn on the position tool; Cholamandalam reached the upper area of the box.
- **Filters:** Not stated (audio pending).
- **Testable:** False — Zones are hand-drawn and exact entry triggers are not stated; could approximate as close above prior swing-high range with stop below range and 2 targets, but that is not specified in the video.
- **Claimed:** Signal screenshots shown as targets hit; no numeric win rate on screen.
- **Source:** [Top Setups of the Week || Gold, Nifty and Forex! || Trade Logic Series](https://www.youtube.com/watch?v=fbah5WDVZ8E) [00:44]-[03:17]

### Intraday supply-zone short (gold / BTC 5m)
- **Style / TF:** intraday · 5m, 2m
- **Indicators / concepts:** supply zone, rejection, risk-reward 1:2
- **Setup:** Price rallies back into a blue box marked under a prior swing-high zone (BTCUSDT 5m ~64,700-64,760 on 10 Aug; XAUUSD 5m ~4,396-4,400 on 11 Aug; XAUUSD 2m ~4,408 area on 12 Aug).
- **Entry:** Sell when price reaches/rejects the supply box (exact trigger not shown). Broker screenshot 11 Aug: XAUUSD sell 3 at 4392.56 and sell 2 at 4395.31, closed near 4372.7.
- **Stop loss:** Above the box (12 Aug 2m position tool: stop 4.954 points, 0.112%).
- **Target:** 12 Aug position tool: target 9.956 points (0.226%), risk/reward 2.01.
- **Filters:** None shown.
- **Testable:** False — Supply boxes are hand-drawn; could approximate as prior swing-high zone: short when high >= zone_lo and close < zone_lo, SL above zone_hi, TP = 2R. Box construction rule not shown.
- **Claimed:** 11 Aug gold: profit 5,937 and 4,516 on two sell tickets; Telegram 'Booked 260++ pips'. 12 Aug gold short: stopped out (-1,008.75 on screenshot, 'Cut your positions'). Crude 13 Aug long: 'Target Hit'.
- **Source:** [This Week’s Market Setups Explained || Trade Logic Series](https://www.youtube.com/watch?v=ICLtOgd6zAA) [04:00]-[06:56]

### Gold short: higher-timeframe supply zone + 5m bearish order block retest
- **Style / TF:** intraday · 5m, higher timeframe for the zone (exact timeframe unreadable)
- **Indicators / concepts:** Fibonacci (grid shown on last chart, level labels unreadable), supply zone, bearish order block, confluence, order block retest, breakdown entry, move stop to breakeven after first target
- **Setup:** Price rallies back into a supply zone drawn across earlier swing highs on the higher timeframe (third visit to the zone on the chart). On the 5-minute chart price spikes into the zone, then a large red candle drops away; the origin of that drop is boxed as a bearish order block lying inside the supply zone. Price climbs back and consolidates sideways inside/under the order block box.
- **Entry:** Short when a red 5m candle breaks down out of the sideways consolidation after the order-block retest (chart label 'Entry Activated' with an arrow at that candle). Telegram shows 'Planning sell in Gold' and 'Be ready' at 14:59, 'Sell now' at 15:00.
- **Stop loss:** Top of the red risk box sits above the consolidation highs, in the upper part of the order-block box (exact price unreadable).
- **Target:** Green target box roughly 2x the stop distance by visual proportion (exact prices unreadable). Telegram: 'First Target hit', then 'Make this trade risk free' (stop to entry), then 'Gold All Targets Smashed', '260++ pips down from our entry in a single candle'.
- **Filters:** Trade only taken where the 5m order block lies inside the higher-timeframe supply zone (confluence). Call was made around 15:00 (Telegram clock; timezone not shown).
- **Testable:** True — HTF: supply_zone = band around prior swing highs that were followed by a strong sell-off; wait for price to re-enter band. 5m: find large bearish candle leaving the zone (range > k*ATR) -> OB = body/range of the candle(s) at the origin of that drop; require OB inside supply_zone; wait for price to return into OB and form N small-range candles; entry short on close below the consolidation low; sl = consolidation/OB high + buffer; tp1 = 1R (move sl to entry), tp2 = ~2R. Zone/OB definitions are approximations of what is drawn; exact rules need the audio.
- **Claimed:** Single example: 260+ pips in favour, all targets hit within about 70 minutes of the call (15:00 call, 16:10 'Boom'). No win-rate claim visible.
- **Source:** [#trading gold](https://www.youtube.com/watch?v=KaMvMI-f7Ds) [00:19]-[00:47], result [00:48]-[01:00]

### Zone reaction with partial booking and breakeven stop (as shown on signal posts)
- **Style / TF:** intraday · 3m, 5m, 15m, 4h, 1d
- **Indicators / concepts:** horizontal support/resistance zones, Fibonacci retracement, trendline, supply zone, demand zone, previous day low (PDL), liquidity sweep, breakout, target 1 / target 2, breakeven stop
- **Setup:** Price returns to a marked higher-timeframe zone or level (demand/supply rectangle, PDL, 4h resistance line, rising trendline).
- **Entry:** Not stated in readable text; charts show entries at the zone after a reaction (e.g. NIFTY bounce from 5m demand box; BTC 15m long after price dipped into a demand box and then broke a small horizontal resistance).
- **Stop loss:** Long/short position tool shows stop just beyond the zone (BTC long: below the breakout candle; USOIL short: above the resistance zone, which was hit).
- **Target:** Two targets shown on the position tool ('Target 1 Hit', 'Target Hit'); signal posts say book partial profit at target 1 and shift SL to breakeven ('make this trade risk free').
- **Filters:** None readable on screen.
- **Testable:** False — Zones are discretionary hand-drawn rectangles; partial-exit-at-T1 + move SL to entry could be coded once zones are defined (e.g. PDL), but zone drawing is not specified.
- **Claimed:** NIFTY 24150 CE trade shown with position details: buy qty 6240 avg 159.52, sell avg 207.84, realised returns about +3,01,541 (INR).
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=LkGQ-CXlRAA) [04:11]-[08:16]

### Short on retest of broken supply rectangle
- **Style / TF:** intraday · 
- **Indicators / concepts:** supply zone, breakdown retest, risk/reward tool
- **Setup:** Price rallies, then drops sharply below a consolidation; a rectangle is drawn over the last consolidation/top before the drop.
- **Entry:** Sell when price pulls back up into the bottom of the rectangle zone (subtitle 'Sell').
- **Stop loss:** Just above the rectangle (tool shows stop 4.0 pts / 0.097% on first sizing; 1.3 pts / 0.031% on refined entry).
- **Target:** Fixed target below (7.8 pts, RR 1.95 on first drawing; 6.0 pts, RR 4.62 on refined entry); TP hit on a large red candle.
- **Filters:** None shown.
- **Testable:** False — Zone is hand-drawn. Approximation: after a bearish break below N-bar low, short on first pullback into the last pre-break consolidation range; stop above range high; target 2-4.6R.
- **Claimed:** 4 trades, 4 green; $32,000+ booked (title/overlay).
- **Source:** [4 Trades, 4 Green ✅ Booked $32,000+ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=nPjIQcMSNhk) [00:04-00:32]

### Supply-zone short on NIFTY with staged profit booking
- **Style / TF:** swing · 15m
- **Indicators / concepts:** supply zone, order block, bearish order block, multi-target exit, move to breakeven (risk-free)
- **Setup:** Price trades up into a marked red supply / 'Bear' order-block zone (shown near NIFTY ~26,000) after a prior rally.
- **Entry:** Short when price enters the drawn supply zone (entry drawn at the zone; exact trigger candle not stated).
- **Stop loss:** Just above the supply zone; on-screen Stop 137.30 points = 0.527% of price.
- **Target:** Staged targets TARGET 1 / 2 / 3; main target shown 359.60 points = 1.379%, giving Risk/Reward Ratio 2.62. Telegram posts show booking ~1/3 of position at each target and moving the trade to risk-free (SL to entry) after Target 2.
- **Filters:** None stated; zone is drawn manually on the chart.
- **Testable:** False — Not reliably codable from OHLCV alone: the supply zone / order block is drawn subjectively on the chart; only the fixed SL (~0.53%) and target (~1.38%, RR 2.62) and staggered 1/3 booking are quantified.
- **Claimed:** Screenshots imply large wins (NIFTY Swing 'TARGET 2 HIT, 240+ points running'; portfolio Total P&L +13,43,512.40) but no verified win-rate.
- **Source:** [#trading Tuesday](https://www.youtube.com/watch?v=ODBCxXqvhE0) [00:13]-[00:52]

### Gold 1m short below supply zone (high RR)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** EMA (short period, ~15?), EMA 200, supply zone, pullback/retest, high risk-reward
- **Setup:** Strong bearish leg on XAUUSD 1m; a supply zone marked at the base of the drop; price pulls back toward the supply zone with the faster EMA overhead.
- **Entry:** Short on rejection near/below the supply zone after the pullback (exact trigger not stated).
- **Stop loss:** Small stop just above entry/supply area (red box; about 2.6-2.9 points per labels).
- **Target:** Fixed target about 13.28 points (0.28%) below entry; risk/reward label about 4.61-5.07.
- **Filters:** Session timestamps around 20:10-20:35 (chart time, 14 Jan 2026), i.e. US session; no other filter shown.
- **Testable:** False — Supply zone is manually drawn; could approximate as: after a large bearish impulse, mark the last up-candle range as supply; short when price retraces into it and closes back below fast EMA; SL above zone, TP = 4.5-5R. Assumption-heavy.
- **Claimed:** Early exit made +1,285 / +1,365 USD; original target was later hit.
- **Source:** [You can do everything right and still not make money! #trading #gold](https://www.youtube.com/watch?v=QYF7By9_o0U) [00:00]-[00:35]

### Supply zone rejection short below moving average (NIFTY/Nasdaq)
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** moving average (single line, length not legible), supply zone, rejection, multiple targets
- **Setup:** Price spikes into a marked supply zone (pink box) above a flattening moving-average line, then falls back below the MA.
- **Entry:** Short on rejection from supply / break back below MA. Telegram NIFTY spot chart: entry 25474, SL 25522.10, T1 25439, T2 25401; another NIFTY swing: entry 25688, SL 25795.60, T1 25536, T2 25439, T3 25306.
- **Stop loss:** Above the supply zone.
- **Target:** Target 1/2/3 lines below; partial booking at T1, 'Final exit at breakeven' for some legs.
- **Filters:** None shown.
- **Testable:** True — Supply zone = prior consolidation high range; short when high enters zone and close < MA; stop = zone_high; targets per fixed points or swing lows.
- **Claimed:** 'Booking 140+ points on NIFTY spot'; a NIFTY 25600 PE trade shown at -62,214.75 loss.
- **Source:** [Is Gold Entering a New Trend? || Trades of the Week🔥](https://www.youtube.com/watch?v=RNNIKpe2rDs) [05:16]-[06:33]

### Short from supply zone after rally, hold for RR without pyramiding
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** supply/demand zones, horizontal levels, position (RR) tool, supply zone, demand zone, risk-reward, no over-pyramiding
- **Setup:** Strong intraday rally from a purple demand/base zone into a drawn pink/red zone at the high; price prints a spike high and red candles below the zone.
- **Entry:** Sell 3.00 lots near 4,167 after rejection below the red zone (as shown on screen).
- **Stop loss:** Red risk box above entry covering the pink zone and spike high (exact price not legible).
- **Target:** Green target box below; position tool shows Risk/Reward ratio about 1.87-1.95 and 'Target 12.681 (0.30%)'. Caption mentions 'at least 5 to 6' (unit unclear).
- **Filters:** None stated visually.
- **Testable:** False — Zones are hand-drawn and the entry trigger is not stated; could approximate as: after N-bar rally, short on first bearish close below spike-high zone, stop above high, target 2R, but this is not the presenter's stated rule.
- **Claimed:** Screen shows open P/L of about +7,757, +7,210 and +7,069 USD on Jun 19 (single trade).
- **Source:** [You don’t always need to pyramid to make more from a trade. #trading](https://www.youtube.com/watch?v=rYSU3VC_lZc) [00:00]-[00:49]

### Daily supply-zone rejection (Bajaj Auto example)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** supply zone, double rejection, wick rejection
- **Setup:** Pink zone drawn from a prior big candle's top (~3,905-3,990) on Bajaj Auto daily; price returned to it twice (grey boxes highlight two rejection candles with upper wicks), then a large red candle (-5.14%, to 3,681.75) followed.
- **Entry:** Not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown; red lines at ~3,904.55 and ~3,772.70 drawn.
- **Filters:** None shown.
- **Testable:** False — Zone is hand-drawn; would need a rule for supply-zone construction (e.g. top of a prior large bearish/bullish candle) and repeated upper-wick touches.
- **Claimed:** None
- **Source:** [Intraday Trading || Nifty Analysis || Stock Selection || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=TZf3HOM5Xe8) [06:26]-[07:37]

### Put buy at supply zone after sharp fall and weak bounce
- **Style / TF:** scalping · 
- **Indicators / concepts:** EMA (two, lengths not labelled), supply zone, demand zone, rising trendline under bounce, downtrend pullback
- **Setup:** Spot in a downtrend (price below EMAs) makes a small bounce on a rising trendline from a demand zone and reaches a pink supply zone just below the EMAs.
- **Entry:** Put bought while spot is at the supply zone (~50490); size scaled 3,600 to 7,200 to 14,400 qty. Exact trigger not stated.
- **Stop loss:** Not shown.
- **Target:** Blue line at 347.45 on the put chart (possibly target); exit taken around 331.
- **Filters:** None visible.
- **Testable:** False — Supply/demand zones and trendline are hand-drawn; entry trigger, stop and target are not stated.
- **Claimed:** Turned -28,567.50 into +4,53,009 total on the day (single put trade +4,44,051.75).
- **Source:** [From loss to big profit 🤑🤑 #banknifty #scalping](https://www.youtube.com/watch?v=a2pyRps2B1I) [00:04]-[00:46]

## Breakout (11)
### Small gold breakout scalp on new high
- **Style / TF:** scalping · 
- **Indicators / concepts:** breakout
- **Setup:** Gold near a high before US open.
- **Entry:** Long only on a new high.
- **Stop loss:** About $3-5.
- **Target:** About $6-7 (1:2).
- **Filters:** Small quantity.
- **Testable:** True — long when high > session high; SL 3, TP 6-7 (gold dollars).
- **Claimed:** None
- **Source:** [Psychology Behind My $125,000 Gold Trade || Live Trading](https://www.youtube.com/watch?v=6jiD-AwViKA&t=0s) [00:00]

### Basic level breakout (described as outdated / often fails)
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout, support, resistance, fake breakout, breakout-to-reversal
- **Setup:** An important horizontal level (resistance) with price approaching from below in a stepped up-move.
- **Entry:** Price breaks above the level ('breakout ho gaya'); old-style practice: stock breaks out, buy it.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Speaker warns that most of the time ('maximum time') breakouts now convert into reversals; caption 'kabhi bhi break out nahi karni hain' (never trade a plain breakout), full condition not captured in captions or audio.
- **Testable:** True — res=rolling max(high,N) excluding current bar; long when close>res. Presented as the naive version that often fails; use as a baseline and measure how often price closes back below res within k bars (breakout-to-reversal rate).
- **Claimed:** Claims plain breakouts worked in 1960-80s but now mostly convert into reversals (no numbers).
- **Source:** [Day 84: Breakout trading explained simply](https://www.youtube.com/watch?v=bcXd6rB8JYs) [00:19]-[00:46]

### Stock breakout-and-retest zones
- **Style / TF:** swing · 15m
- **Indicators / concepts:** Fibonacci retracement (Eicher Motors), breakout, retest of zone, demand zone
- **Setup:** Shaded horizontal zones drawn at prior resistance (Wipro, Biocon) or prior demand (Axis Bank, Eicher Motors), with price breaking above or pulling back into them.
- **Entry:** Not stated.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None visible.
- **Testable:** False — Zones are hand-drawn; no explicit rules visible.
- **Claimed:** None
- **Source:** [Nifty Breakout? || Market Analysis for Tomorrow || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=IG0tXTzejU8) [04:05]-[05:05]

### Multi-day high/low body breakout (BTC)
- **Style / TF:** intraday · 1d
- **Indicators / concepts:** breakout, fair value gap
- **Setup:** BTC respecting prior marked levels.
- **Entry:** Long when a candle body breaks above the 4-day (Wed-Sun) high / Sunday high; short when price breaks the last 3 days' (Fri-Sun) low around 8830/8832 (as captioned).
- **Stop loss:** Not stated.
- **Target:** Long: 82911 then 83510 (as captioned). Short: 79817-79818, then an unfilled FVG below.
- **Filters:** Breakdowns tend not to retest much.
- **Testable:** True — long if close > max(high[-4d:]); short if close < min(low[-3d:]).
- **Claimed:** None
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=184s) [03:04]

### N-pattern breakout
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** breakout, N-shape, power candle, retest
- **Setup:** A marked level/zone. Never trust a direct breakout, however powerful. Require an 'N' shape near the level: price rises, pulls back (higher low), then breaks (for sell: falls, bounces to a lower high, then breaks down).
- **Entry:** Enter on the breakout after the N forms, with a power candle.
- **Stop loss:** Below the N's pullback low (shown on chart; visual).
- **Target:** Not specified.
- **Filters:** Breakout trading called the weakest style; use only with N-shape quality filter.
- **Testable:** True — At level L: require swing high near L, then swing low > prior swing low, then close > L with large body; SL = that swing low.
- **Claimed:** None
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [44:49]-[47:54]

### Breakout of point-4 high with power candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout, breakdown, power candle, market structure
- **Setup:** Same 1-2-3-4 trend structure; price comes back to the point-4 swing level.
- **Entry:** Buy when price breaks above the point-4 high with a big 'Power Candle' (captions 'bhi breakout', 'to hum yahan bhi buy kar sakte'). Downtrend: on the breakdown below point 4, a big red power candle is required before selling ('Is breakdown pe ... Humko power candle chahiye').
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Breakout candle must be a strong, large-bodied candle; size threshold not stated.
- **Testable:** True — After H4 and a pullback, buy when close > H4 and the candle body is large (e.g. body >= 0.7*range and range >= k*ATR(14); thresholds are assumptions). Mirror for breakdown below L4 in a downtrend.
- **Claimed:** None
- **Source:** [Day 51: Rejection Candle Vs Power Candle In Breakouts 📊](https://www.youtube.com/watch?v=mlrWUBI_Bp8) [00:17-00:43]

### Breakout with close, displacement and retest (long)
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** breakout, candle close confirmation, momentum, displacement, retest, resistance turned support
- **Setup:** A clear resistance level. Price breaks it and the candle closes above the level (not just a wick). A real breakout often shows strong momentum: price does not only cross the level but also moves far away from it (displacement).
- **Entry:** After the breakout, if price comes back and tests the old resistance as support and then moves up again from there, that gives additional confirmation; the diagram marks 'entry LONG' at the retest point on support.
- **Stop loss:** Below the support (old resistance) level - red stop-loss box drawn just under the retest level in the diagram. Not stated verbally.
- **Target:** Green target box drawn above the breakout high; no target rule or RR ratio stated.
- **Filters:** Check 1: candle must close above resistance (wick-only break is risky). Check 2: displacement/strong momentum away from the level (but a strong candle is still no guarantee). Check 3: retest holds as support. Captions also note a retest does not always happen ('No retest' path shown).
- **Testable:** True — R = resistance (e.g. prior N-bar high). Breakout bar: close > R and (close-open) > k*ATR(14) and close - R > d*ATR (displacement; k, d undefined). Then within M bars: low <= R*(1+tol) and close > R (retest holds, price moves up again) -> long at close. Stop = R - buffer (or retest bar low). Target = parameter (e.g. 2R) since none stated.
- **Claimed:** None
- **Source:** [Breakout vs Fakeout: How to Identify a Real Breakout and Avoid Traps!](https://www.youtube.com/watch?v=Mu5LM_akbrI) [00:19]-[00:50]

### Breakout and retest
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout, retest, support/resistance flip
- **Setup:** Graphic: level broken ('BREAKOUT'), price returns to the level ('RETEST') and continues. Captions: 'Support pe', 'support toote to', 'toot ke retest to'.
- **Entry:** On the retest of the broken level; exact trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — level broken at bar b (close crosses level); within K bars price returns to level +/- tol and closes back in breakout direction -> entry (K, tol undefined)
- **Claimed:** None
- **Source:** [Check Out The Related Video Below For The Full Video](https://www.youtube.com/watch?v=rRfTY4FR7BM) [00:11]-[00:23]

### Breakout and retest of horizontal resistance
- **Style / TF:** swing · 
- **Indicators / concepts:** breakout, retest, resistance turns support, horizontal level
- **Setup:** Price ranges below a horizontal resistance level (multiple touches shown in diagram).
- **Entry:** Diagram only: price breaks above the level, then pulls back to retest it from above; continuation up follows. Exact entry trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — res = rolling_max(high, N)[1]; breakout = close > res; after breakout within M bars: retest = low <= res*(1+tol) and close > res; enter long on retest bar close (N, M, tol undefined in video)
- **Claimed:** None
- **Source:** [What is Breakout and Retest Strategy? || Booming Bulls #shorts](https://www.youtube.com/watch?v=TI8rigg6mpo) [00:08], [00:30]-[00:35]

### Multi-test resistance breakout with rising lows (A-B-C-D)
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout, resistance zone, multiple tests, higher lows, distance to level, consolidation before breakout, pullback before breakout
- **Setup:** A horizontal resistance zone tested several times; swing lows between tests are rising (A < B < C < D) so each new attempt starts closer to the zone. Immediately before the break, price either consolidates a little or pulls back slightly beneath the zone (one of the two is sufficient).
- **Entry:** Buy the breakout above the resistance zone once this structure is present (exact trigger, e.g. close above zone, not stated).
- **Stop loss:** Not stated.
- **Target:** Not stated. 'Petrol / distance' point refers to how far price must travel from the last swing low to the level, not a profit target.
- **Filters:** Avoid a direct breakout on the first approach without prior tests (stated as very low chance). Require pre-breakout consolidation or pullback (either one is OK). Prefer the last swing low (D) close to the level (short distance).
- **Testable:** True — res=rolling max(high,N); count touches where high>=res*(1-tol) separated by swing lows; require >=2-3 touches and each swing low higher than previous; distance=(res-last_swing_low)/ATR small; require last k bars range small (consolidation) OR a pullback below res within k bars; long when close>res. Stop/target unspecified; evaluate forward returns vs first-touch breakouts.
- **Claimed:** 60-70% chance that the market goes up for this structure (verbal claim, stated in audio and captions); first-approach direct breakout described as very low chance.
- **Source:** [Day 85: How To Trade Breakouts Properly](https://www.youtube.com/watch?v=wvPzUW4Hvgw) [00:11]-[01:08]

### Breakout level with orders/stops above (failed breakout example)
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout, horizontal resistance, equal highs, orders above level, stop-loss cluster, false breakout
- **Setup:** Horizontal level touched more than once (equal highs) after an up-move; drawing notes '10000+ Order' and 'Stoploss' sitting above the level.
- **Entry:** Not shown. Sketch shows both a continuation arrow up and a reversal arrow back below the level after the break.
- **Stop loss:** Not shown for the trader; 'Stoploss' is written as orders resting above the level.
- **Target:** Not shown. Chart example shows a sharp decline after the circled poke at the top line.
- **Filters:** None visible.
- **Testable:** False — Pattern is detectable (N equal highs within tolerance, then a bar whose high exceeds the level and closes back below), but direction, entry, stop and target are not stated on screen, so no trade rule can be coded yet.
- **Claimed:** None
- **Source:** [Breakout Trading Strategy serect 🤫](https://www.youtube.com/watch?v=4rggrjUoo_U&t=56s) [00:56]

## Demand Zone (9)
### Gold long from zone after pullback (visual)
- **Style / TF:** intraday · 
- **Indicators / concepts:** demand zone, pullback, risk/reward 1:3
- **Setup:** Gold made a move, pulled back into a marked green zone/level ('market do important ... beech mein dekho').
- **Entry:** Buy at the zone ('we have to go long', 'with 5 lots', 'buy kar liya hai').
- **Stop loss:** Below the zone (red box under entry); exact value not stated.
- **Target:** Fixed target above; boxes show RR 2.92-3.01 then 3.95 and 5.65; caption 'aapke liye 1:3'.
- **Filters:** None stated.
- **Testable:** False — Zone is hand-drawn; no rule for zone definition shown. Could be approximated as buy on retest of prior breakout level with stop below level and 3R target, but parameters are not given.
- **Claimed:** Overlay claims $15,000+ booked live; caption says ~2,000 risked to make 6,000-7,000; P&L counter up to +6,755.
- **Source:** [Booked $15,000+ Live on YouTube ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=9rSHxlevuKE) [00:22]-[00:43]

### Gold 'Negative RRR' setup near demand zone/trendline
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** EMA (label faint, possibly EMA 200), demand zone, rising trendline, negative risk-reward, breakeven exit
- **Setup:** XAUUSD 5m; purple demand zone below price and a rising blue trendline channel; price rallies back from the zone.
- **Entry:** Visual only: position boxes where the stop box is larger than the target box, labelled 'Negative RRR Setup'.
- **Stop loss:** Visual only: stop box larger than target (risk greater than reward).
- **Target:** Small target box; one trade labelled 'Breakeven Exit' (03:36), another short labelled 'Target Hit' (05:21).
- **Filters:** Not stated.
- **Testable:** False — Entry trigger not stated; only the label 'Negative RRR' (target smaller than stop) is visible.
- **Claimed:** None
- **Source:** [Top Setups of the Week || Gold, Nifty and Forex! || Trade Logic Series](https://www.youtube.com/watch?v=fbah5WDVZ8E) [03:26]-[06:21]

### Breakout-candle base as demand zone, prior swing high as upside reference (inferred from drawings)
- **Style / TF:** swing · 15m, 1h
- **Indicators / concepts:** demand zone, breakout of descending channel, prior swing high as target, multi-timeframe view
- **Setup:** Gold has broken up out of a descending blue channel band and rallied; price is consolidating just above the breakout candle (close 4,493.118 on screen).
- **Entry:** Not stated on screen. A teal box is drawn from 4,444.472 to 4,486.453 around the breakout candle of Fri 27 Mar '26, implying a buy/hold zone on a pullback.
- **Stop loss:** Not shown.
- **Target:** Not stated; a horizontal line is drawn at the prior swing high 4,598.272, the nearest overhead reference.
- **Filters:** None visible.
- **Testable:** False — Zone and level are hand-drawn and no rule text is shown; the logic is inferred from the drawings only. Audio needed to confirm the rules.
- **Claimed:** End card shows gold at 4,572.09 (+76.82, +1.71%) on 30 March 2026 after moving up from the marked box; no win-rate claim.
- **Source:** [On-point analysis, no noise—just pure market clarity. 📊  #gold](https://www.youtube.com/watch?v=iEjm0jj66NI) [00:28-00:45]

### Reliance swing: sweep of recent level instead of waiting for deeper zone
- **Style / TF:** swing · 1w, 1d, 1h
- **Indicators / concepts:** demand zone, liquidity sweep, stop hunt, opening range
- **Setup:** Weekly/daily zone marked from the wick low to the body of a candle where price previously gapped down and rallied explosively. Price did not reach the zone; instead swept a recent level, hunting long stop losses, then turned up. 'Present price action matters more than past.'
- **Entry:** Entered on 14 October on the hourly chart after price closed above the opening range near the sweep.
- **Stop loss:** Below the entry candle.
- **Target:** Initial target hit; larger target planned (not stated).
- **Filters:** None
- **Testable:** False — Zone and levels visual only; approx: daily low < recent swing low then hourly close > opening range high -> long, SL below candle.
- **Claimed:** Telegram followers in profit 'around 2-3.6%' or '32.6%' (captions unclear); Rs 1.4 lakh open profit.
- **Source:** [Should You Invest in the Stock Market Right Now? || ₹1 Cr Free Brokerage](https://www.youtube.com/watch?v=kbYrqnsQK2E&t=241s) [04:01]

### 1:1 RR zone trade (NIFTY / Tata Motors PV)
- **Style / TF:** intraday · 3m, 5m
- **Indicators / concepts:** horizontal zone, demand zone, supply zone, fixed risk-reward 1:1
- **Setup:** Price at a marked horizontal zone (NIFTY 5m demand ~23,880-23,895 on 27 Jul; TMPV 3m zone ~326 on 28 Jul).
- **Entry:** NIFTY: long ~23,922; TMPV: short ~325.6 after gap down below zone.
- **Stop loss:** NIFTY: 71.65 pts (0.30%) below entry; TMPV: 0.75 (0.23%) above entry.
- **Target:** Equal to stop distance: position tool shows 'Risk/reward ratio: 1'.
- **Filters:** None readable.
- **Testable:** False — Zones are hand drawn; only the 1:1 bracket is codeable.
- **Claimed:** TMPV position screenshot shows profit ~+5,995 (approx., small text).
- **Source:** [Trading Setups That Worked This Week || Trade Logic Series](https://www.youtube.com/watch?v=KnGweRCmB3Y) [02:03]-[02:13], [05:35]-[05:52]

### Long from demand-zone wick, hold for breakout above range top
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** moving average (single blue line, period not visible), demand zone, range / consolidation, resistance box, liquidity wick, breakout, patience
- **Setup:** Price consolidates under a red horizontal resistance box; a green demand zone is marked below the range. Price spikes down and wicks into the green zone.
- **Entry:** Long after the wick into the green demand zone, entry inside the range below the red box (position tools shown at about 4,982-4,987).
- **Stop loss:** Below the wick low / at or under the demand zone; position tools show stops of about 0.159%-0.191% (7.9-9.5 points).
- **Target:** Above the red range-top box; position tools show targets about 0.320%-0.356% (15.9-17.8 points), risk/reward about 1.6-2.0 shown.
- **Filters:** None visible.
- **Testable:** False — Partially codable: define range high/low over N bars; demand zone = prior support below range; enter long when a bar wicks below range low into zone and closes back inside; SL below wick low; TP = entry + 2R (above range high). Zone drawing rules not stated on screen.
- **Claimed:** None
- **Source:** [Patience in trading isn’t optional in Trading!📈 #trading](https://www.youtube.com/watch?v=NE9chLefcSg) [00:19-01:25]

### Gold 1m demand-zone retest long
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** moving average (blue line, period not shown), demand zone, retest, recent low stop, round number, risk-reward, trailing stop
- **Setup:** A demand box is drawn around an earlier sharp spike low (about 4,965-4,975 on the 1m chart). Price sells off and returns into/onto this box, forming a higher-or-equal low there.
- **Entry:** Long after price taps the demand box and bounces (Telegram: 'Long'); chart long position entry about 4,982.57.
- **Stop loss:** 'Recent Low SL' - below the recent swing low at the zone; chart stop about 4,973.97. Bias invalid if market makes a new low.
- **Target:** Chart target 5,028.31 (near prior high ~5,020-5,028). Management: shift to breakeven once in profit ('Alright! Shift breakeven now'); hold for at least the same high of $5,020; if holding big profits, trail the stop candle-to-candle on the 1-minute chart. Claimed RRR 1:4.5.
- **Filters:** Friday session (title). $5,000 round number is the 'next hurdle' - break and sustain above it expected to give a good day. If a new low forms, skip the day; if a good bounce comes with analysis intact, take a 2nd trade of the day and accept the outcome.
- **Testable:** True — 1m XAUUSD. zone_low = min(low) of prior spike swing; zone_high = zone_low + zone_width (width undefined; ~10 in video). Long when low <= zone_high and low > zone_low and close > open (bounce). SL = recent swing low (lowest low of last N bars, N undefined). Move SL to entry after price gains ~1R (rule not quantified). Trail: after reaching big profit, SL = low of previous 1m candle. TP = prior session high or ~5R. Skip further longs that day if a new low below zone_low prints.
- **Claimed:** Telegram: '440 PIPS', 'RRR 1:4.5', '$67,000 from Vacation'; account history shows profit 67,796.45.
- **Source:** [#trading gold on Friday](https://www.youtube.com/watch?v=OHOPn9c1AW8) [00:00]-[00:24], [01:01]-[01:43]

### Demand-zone / trendline long with tiered targets (BEL 30m, gold 5m)
- **Style / TF:** swing · 5m, 30m
- **Indicators / concepts:** demand zone, rising trendline, multiple targets, stop tightening
- **Setup:** Price pulls back to a rising trendline and/or a marked demand zone (purple/blue box) after a fall.
- **Entry:** Telegram text for BEL: swing short-term buy may come if a good green candle forms above the zone. Long box starts at the bounce candle.
- **Stop loss:** Below the zone/trendline (red box). Gold example annotates 'SL tighten' once price moves up.
- **Target:** Target 1, Target 2, Target 3 horizontal lines above; BEL final target hit 3.70%+.
- **Filters:** Green confirmation candle above the zone.
- **Testable:** True — Zone = prior base range; trigger when bullish candle closes above zone_high after touching zone; stop = zone_low; targets at 1R/2R/3R or prior highs; move stop up after T1.
- **Claimed:** BEL Feb futures +1,17,277.50 (qty 2850); BEL final target 3.70%+.
- **Source:** [Is Gold Entering a New Trend? || Trades of the Week🔥](https://www.youtube.com/watch?v=RNNIKpe2rDs) [02:37]-[03:27]

### Gold long on pullback inside range above shaded zone (visual only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** rising average line inside shaded zone (unlabelled, possibly anchored VWAP), volume, demand zone, consolidation, pullback entry, risk-reward box
- **Setup:** Sharp impulsive up-move, then price ranges sideways just above a shaded purple zone drawn from the impulse base; a rising average line runs inside the zone.
- **Entry:** Long after a pullback candle to the lower part of the range, entry near a horizontal line at the range low (exact trigger not stated on screen).
- **Stop loss:** Small stop just below the entry (red box), roughly 2.7 points on the position tool.
- **Target:** Near or above the prior swing high of the range; position tool shows risk/reward about 5.3.
- **Filters:** None visible.
- **Testable:** False — Not testable: zone construction, the line inside the zone and the entry trigger are not explained without audio.
- **Claimed:** On-screen caption 'TARGET HIT'; session total '$14,000 BOOKED LIVE ON YOUTUBE' across three trades (one loss).
- **Source:** [New trading era begins 🚀 New tested strategies worked. Stay tuned 📈 Join our YouTube live!](https://www.youtube.com/watch?v=ToJVKysy3yQ) [00:06-00:41]

## Support Zone (8)
### Long from support zone after wick sweep, target prior high
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** support zone, liquidity wick, risk-reward tool
- **Setup:** Grey support zone drawn under prior swing lows; price falls into the zone with a long lower wick below it, then bullish candles return above the zone.
- **Entry:** Long on a strong bullish candle after the wick into support (00:14-00:16, caption 'Yahan buy mein click kar do').
- **Stop loss:** Just below the low of the wick into the zone (caption 'mera low yeh wala hai'); shown as 4.828 (about 4.8 dollars / '48 pips').
- **Target:** Prior swing high (green line); shown as 12.144 (about 12 dollars / '120 pips'), R:R 2.52.
- **Filters:** None shown.
- **Testable:** True — zone_low = min of recent swing lows (zone defined by >=2 touches); trigger when low < zone_low then close > zone_high (bullish reclaim); entry = close; stop = that bar's low (or lowest low of sweep); target = most recent swing high above entry; skip if (target-entry)/(entry-stop) < 2.
- **Claimed:** Example trade closed at target with R:R 2.52.
- **Source:** [This TradingView Tool Makes Risk Easy To Understand](https://www.youtube.com/watch?v=-cVsv7CrYc4) [00:13]-[00:38]

### Daily long from major multi-year support zone with partial booking at T1
- **Style / TF:** swing · 1d
- **Indicators / concepts:** moving average line on daily chart (unlabelled), support zone, range bottom, risk-reward box, partial profit booking, risk-free trade (stop to entry)
- **Setup:** Stock falls sharply from its highs back into a horizontal support zone that marked the bottom of a multi-year range (drawn as a purple band on the daily chart).
- **Entry:** Long after price touches the zone and a green candle bounces from it; entry just above the zone (Telegram: 'Taking support from very important area, bullish momentum might come').
- **Stop loss:** Below the support zone (box label 'Stop: 128.50', apparently a distance, not a price).
- **Target:** Box label 'Target: 388.55', apparently a distance; about 3:1 reward to risk by the labels. T1 hit at 6%+; book partial profits there and make the trade risk-free; final target hit at 11%+.
- **Filters:** Daily timeframe; support must be a 'very important' long-term area.
- **Testable:** False — Zone is hand-drawn. Approximation: on daily bars, define support as the low band of the last N years; go long when low enters the band and the bar closes green above it; stop below band; T1 = +6%, move stop to entry, final target about 3R or +11%.
- **Claimed:** Telegram: T1 6%+ move, final target 11%+ move captured; broker row shows TCS DEC FUT P&L +6,98,214.99.
- **Source:** [Swing #trading](https://www.youtube.com/watch?v=6qyYz9j27vM) [00:14-01:24]

### Gold long from prior-reaction support after sharp sell-off, target below supply box
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** support zone, prior swing lows, supply zone, risk-reward position tool
- **Setup:** Visible only: on 5m, earlier reaction lows (circled at ~07:00-08:00 and ~12:30) mark a horizontal support level drawn as a red line (~4,817). Price drops sharply into/near this line late in the session (~20:50) and bounces.
- **Entry:** Long on the 1m chart after the bounce off the red support line, once price has rallied and is consolidating (entry ~4,837-4,838; broker card shows 4838.21). The exact trigger candle is not stated.
- **Stop loss:** Below the consolidation lows after the bounce, above the red support line. Boxes progressively tightened: ~11.9 points (RR ~1.76), then 9.117 points (0.188%, RR 2.3); final box shows stop 4.732 points (0.098%), i.e. the stop was tightened.
- **Target:** Just below a blue rectangle (supply zone) drawn at the start of the earlier sell-off (~4,853-4,858). First box: target 20.941 points, RR 2.3; final box: target 15.141 points, RR 3.2, closed at target (~4,852.9).
- **Filters:** None visible beyond the support/supply levels. Trade taken around 21:00-21:25 IST (chart clock UTC+5:30).
- **Testable:** False — Partially codeable but rules unstated: support = cluster of prior swing lows on 5m; signal when price trades to support and the next 1m candles close back above it; stop below post-bounce low; target = bottom of the zone where the prior impulsive sell-off started. Zone drawing and trigger are discretionary, so not testable as shown.
- **Claimed:** Title claims the strategy made $14,000; broker screenshot shows profit 14,720 on XAUUSD buy 10 lots (4838.21 -> 4852.93). Single trade only.
- **Source:** [Gold Trading Strategy That Made $14,000!💰](https://www.youtube.com/watch?v=CHD5Rx8Sj8I) [00:17]-[04:50]

### 5m symmetric triangle breakdown after failed zone/trendline hold
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** horizontal zone, rising trendline channel, symmetric triangle trendlines, support zone, trendline retest, symmetric triangle, breakdown, gap down
- **Setup:** Price had broken above a horizontal zone and retested zone + rising trendline; later price compresses into a symmetric triangle (lower highs, higher lows).
- **Entry:** Not stated on screen; chart highlights the candle closing below the triangle's lower trendline (~24,772 around 14:35 on 2 Aug 2024).
- **Stop loss:** Not shown.
- **Target:** Not shown; price fell to ~24,714 by 15:10 and closed 24,699.45.
- **Filters:** None visible.
- **Testable:** True — On 5m, fit lines to last N swing highs (descending) and swing lows (ascending); if converging, flag close < lower line as bearish breakdown. Entry/stop/target undefined in video.
- **Claimed:** Positions screen: Total P&L +28,194 (NIFTY 24500 CE short 4000 qty avg 333.67 +3,14,710; NIFTY 25500 CE long 4000 qty avg 5.64 -5,570; SENSEX 81200 PE +1,54,912). Earlier screen: -4,35,858 mostly from BANKNIFTY AUG 52400 PE (-4,07,959).
- **Source:** [Extreme Gap Down !! #trading #optionstrading](https://www.youtube.com/watch?v=dmQZs0IjW1c) [00:33]-[00:45]

### Support zone double bottom (forex/gold illustration)
- **Style / TF:** intraday · 
- **Indicators / concepts:** support zone, double bottom, price action, market continuity / no gaps
- **Setup:** Horizontal support zone drawn on a forex/gold chart; price returns to it and forms a 1st bottom then a 2nd bottom at the same area.
- **Entry:** Not shown on screen; only the two bottoms are circled and price then rises.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Graphic implies the setup works better in continuous (24h) markets like forex/gold than in gap-prone Indian stocks.
- **Testable:** False — Double bottom at a support zone could be detected from OHLCV (two swing lows within a tolerance of a prior support level), but entry trigger, stop and target are not shown, so the rule is incomplete.
- **Claimed:** None
- **Source:** [Is Price Action in Forex better than Stock Market? #trading #boomingbulls](https://www.youtube.com/watch?v=GecYzEvSBLk&t=26s) [00:26]

### Weekly + daily support-zone accumulation buy (IndusInd Bank example)
- **Style / TF:** positional · 1w, 1d
- **Indicators / concepts:** support zone, multiple retests of base zone, accumulation, momentum shift
- **Setup:** As written in the Telegram post shown on screen: a strong support zone visible on both weekly and daily charts, retested several times (read as accumulation), with momentum starting to turn up. On the chart the zone is a shaded box under price, roughly 710-750 on IndusInd Bank (estimated from the price axis).
- **Entry:** Not stated on screen. The measurement tool starts at about 758.5 on Mon 20 Oct 2025, i.e. just above the shaded zone on the day of the post.
- **Stop loss:** Not shown.
- **Target:** Not shown. Chart measurements only document the outcome: +133.80 points (+17.64%) to the high near 892, and +89.05 points (+11.74%) to the price at recording time (848.25).
- **Filters:** Post describes it as suited to long-term investors and tied to the Muhurat Trading session (Diwali, 20 Oct 2025).
- **Testable:** False — Not testable as shown: the support zone is hand-drawn and no entry trigger, stop or target is given. A rough proxy would be: weekly and daily lows cluster within X% of the same price on >= 3 separate touches, then buy when daily close moves above the cluster high; parameters would be invented, not from the video.
- **Claimed:** On-screen measurement: IndusInd Bank up 17.64% at the high and 11.74% at recording time from the 20 Oct 2025 level.
- **Source:** [#trading stock market](https://www.youtube.com/watch?v=Hw_orxXG4Pc) [00:23]-[01:16]

### Daily support-zone rejection swing long (SBI Life example)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** moving average (grey line, length not shown), trendline, support zone, wick rejection, multiple targets, trailing stop along trendline, partial profit booking, move stop to breakeven
- **Setup:** Price falls back into a previously marked horizontal grey support zone on the daily chart (about 1,745-1,755 on SBI Life) and prints a long-lower-wick candle that closes back above the zone (circled on chart).
- **Entry:** Long after the rejection candle (Telegram: 'BUY SBILIFE 25AUG FUT', 30 Jun 2026, 03:26 PM). Exact trigger not shown.
- **Stop loss:** Below the zone/wick low (red box under entry, stop about 57.8 points, 3.27% shown on the position tool).
- **Target:** Position tool shows target 57.8 points (RR 1:1 on the first box); later chart shows Target 1, Target 2, Target 3 levels above. Telegram: Target 1 hit at ~4.5% move, book partial profits, move SL to breakeven; then 7.5% move, 2/3 quantity booked and rest trailed.
- **Filters:** None shown beyond the support zone.
- **Testable:** True — zone = manually defined support band [z_lo, z_hi]; signal = low <= z_hi and close > z_hi and (min(open,close)-low) >= k*abs(close-open); entry next open; sl = low_of_signal - buffer; tp1 = entry + 1R (book partial, move SL to entry), trail rest; zone definition is discretionary
- **Claimed:** Telegram screenshots: Target 1 hit with 4.5%+ move; later 7.5%+ move with 2/3 quantity booked.
- **Source:** [This Week’s Market Setups Explained || Trade Logic Series](https://www.youtube.com/watch?v=ICLtOgd6zAA) [02:10]-[03:49]

### Intraday short on breakdown of a marked support zone (trade screenshots)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** moving average (grey line, likely the 200 EMA used later in the video), support zone, range breakdown, short position tool, stop above broken zone
- **Setup:** Price ranges above a shaded horizontal support band; in the Adani Ports screenshot price is also below a declining moving average.
- **Entry:** Shown only as a chart screenshot: short after a large red candle closes below the shaded support band (Tata Motors) / after price rejects the underside of the pink zone (Adani Ports). Exact trigger not readable.
- **Stop loss:** Red box of the short position tool sits just above the broken support zone.
- **Target:** Green box extends to the next lower horizontal level; both trades are shown reaching it. RR not readable.
- **Filters:** None visible.
- **Testable:** False — Not codable as shown: the support zones are hand-drawn and the entry/stop/target prices are unreadable in the frames. Rough idea only: short when a 15m candle closes below a multi-touch support band, stop above the band, target next prior swing low.
- **Claimed:** Broker position screenshots: total P&L about -114.75 at entry, then about +6,503.50 with both positions, then about +12,611.65 after both closed (Tata Motors and Adani Ports shorts).
- **Source:** [Nifty Flag & Pole Breakout || Market Analysis for Tomorrow || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=p3-6osc15sk) [00:57]-[01:38]

## Fair Value Gap (8)
### Higher-timeframe FVG fill then lower-timeframe FVG rejection short
- **Style / TF:** intraday · 1d, minute (exact value not visible)
- **Indicators / concepts:** fair value gap, pullback, rejection, multi-timeframe
- **Setup:** After a large bearish day, price rallies back up to fill the fair value gap above (shown on the daily chart, captions at 00:17-00:20).
- **Entry:** On a minute timeframe, after a pullback, price rejects from a fair value gap; a sell is placed (captions 00:27-00:36). Exact trigger candle not stated.
- **Stop loss:** Red risk box drawn above the entry on the position tool; exact placement rule not stated.
- **Target:** Green reward box to a lower level (purple zone / blue line); profit booked around +10,000 to +11,000. RR not stated.
- **Filters:** None visible.
- **Testable:** False — Partially codable: detect daily 3-candle FVG above price after large down day, wait for price to enter it, then on intraday chart short on rejection at an intraday FVG. Exact entry/stop/target rules missing without audio.
- **Claimed:** Single trade shown with P&L about +11,010 at peak and '$10,000' overlay; no win-rate claim.
- **Source:** [Be Greedy Towards Target, Not Stop Loss](https://www.youtube.com/watch?v=0xPZY1oilY8&t=17s) [00:17]

### Fair value gap retest entry (with 2-respect rule on 1m/5m)
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** fair value gap, imbalance
- **Setup:** Three-candle pattern: bullish FVG exists when candle 3's low wick is above candle 1's high wick (space between them); bearish is the mirror. Only unfilled gaps count. Some FVGs may be drawn body-to-body.
- **Entry:** Buy when price enters the bullish FVG (around its 50% shown). Advanced rule: on 1m/5m do not buy the first or second touch; if the FVG has held (been respected) twice, the third or fourth tap that sweeps those two touches without fully invalidating the FVG is the trade.
- **Stop loss:** Below the FVG (for bullish).
- **Target:** Not numerically stated; shown on chart.
- **Filters:** Speaker trades 1m and 5m by default.
- **Testable:** True — bull_fvg if low[i] > high[i-2]; zone=[high[i-2], low[i]]; count touches; enter long on touch #3 if price never closed below zone low; stop = zone low - buffer.
- **Claimed:** None
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=1228s) [20:28]

### FVG retest / bear flag short (NASDAQ)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** fair value gap, retest, bear flag
- **Setup:** Market falling with no support nearby.
- **Entry:** Mark bearish FVG; short after price retests it and turns down (bear flag visible).
- **Stop loss:** Above FVG; this example was stopped out (~$300 loss).
- **Target:** Not stated.
- **Filters:** None.
- **Testable:** True — Bearish FVG = low[t-2] > high[t]; short when price re-enters gap and closes below its lower bound; SL above gap top.
- **Claimed:** This trade lost ~$300.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s) [09:11]-[10:13]

### Wait for FVG respect before shorting a breakdown (gold, 5m)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** fair value gap, lower high lower low
- **Setup:** 5m structure making lower highs/lower lows, then a sharp breakdown (CPI day) leaving a bearish FVG.
- **Entry:** Do not short on first touch of the FVG; wait until price shows respect/rejection from the FVG, then short.
- **Stop loss:** Above FVG; tightened quickly as price had already fallen a lot.
- **Target:** Not numerically stated; profit ~$6500-7000 (about 1.5x the $4000 losses).
- **Filters:** Speaker does not trade news separately; holds only if the trade already exists.
- **Testable:** True — bear FVG in downtrend; wait for candle that wicks into FVG and closes below FVG low (rejection); short; stop above FVG high.
- **Claimed:** ~$6500-7000 profit on this trade.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=427s) [07:07]

### Bullish Fair Value Gap (3-candle gap) retracement
- **Style / TF:** intraday · 
- **Indicators / concepts:** fair value gap, block order / order block, impulse move, retracement
- **Setup:** Three-candle pattern: candle 1, a large bullish impulse candle 2, candle 3. The gap between candle 1's high and candle 3's low (not overlapped by wicks) is the Fair Value Gap. Drawn after a sharp rally from a 'Block order' base.
- **Entry:** Not explicitly stated on screen; drawings show price retracing down after the impulse and then rallying again, implying a long on the retrace into the gap/block-order zone.
- **Stop loss:** Not stated on screen.
- **Target:** Not stated on screen; drawing shows continuation above the prior high.
- **Filters:** Shown as applicable to forex, crypto and gold.
- **Testable:** True — fvg_bull[i] = low[i] > high[i-2] and close[i-1] > open[i-1]; zone = (high[i-2], low[i]). Long when later bar's low trades into zone (low <= low[i]) while close stays above high[i-2]. Stop and target must be chosen by tester (not given), e.g. stop below zone/candle-1 low, target prior swing high.
- **Claimed:** None
- **Source:** [Let's learn Fair Value Gaps! #trading](https://www.youtube.com/watch?v=kMmTfOhz5-A) [00:12]-[01:09]

### Inverse FVG (IFVG) retest short as entry confirmation
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** fair value gap, inverse fair value gap, three-candle imbalance, retest, confirmation
- **Setup:** Bias already decided (series steps 1-3, not shown). A bullish FVG exists: gap between candle-1 high and candle-3 low around a large candle 2. Price then breaks down through this FVG (caption: if price breaks it, call it inverse).
- **Entry:** Short when price returns into the broken (inverted) FVG zone; chart shows short position tool placed at the zone after the breakdown candle.
- **Stop loss:** Above the inverted FVG zone (stop shown about 0.12-0.13% above entry on the example).
- **Target:** First drawn target about RR 1.27-1.37 (0.16%); later drawn to RR 4.23-4.33 (0.54-0.56%); a final version shows trade closed at RR 2.17 (0.28%). No fixed target rule visible.
- **Filters:** Used only as step 4 'confirmation' after direction is known; earlier steps not shown in this video.
- **Testable:** True — bull_fvg[i] = low[i] > high[i-2] (zone = high[i-2]..low[i]); inverted when close[j] < high[i-2] for j>i; short when later bar trades back up into zone (high[k] >= high[i-2]) and closes below zone top; stop = zone_top (low[i]) + buffer; target = entry - R*risk with R in {1.3, 2, 4}; bias filter undefined
- **Claimed:** Single example on chart: closed RR 2.17 (target 293.41, 0.28%); alternate drawings show RR 1.27-1.37 hit and RR 4.23-4.33 open.
- **Source:** [Fair Value Gap Can Be Your Entry Trigger 📊](https://www.youtube.com/watch?v=LOJPJyUd66o) [00:13]-[01:14]

### IFVG buy with fixed 1:2 plan and staged breakeven/trail management
- **Style / TF:** intraday · 
- **Indicators / concepts:** fair value gap, inverse fair value gap (IFVG), breakeven stop, trailing stop, trade management
- **Setup:** Price falls and leaves a bearish fair value gap (drawn as a 3-candle gap on the way down).
- **Entry:** Buy when price breaks back up through the fair value gap, turning it into an IFVG (captions 'IFVG ko tod', 'Tumne naya buy').
- **Stop loss:** Fixed stop sized at 5,000 rupees risk (written 'SL -5000'); exact price placement not shown. Do not exit before SL or target.
- **Target:** +10,000 rupees (2x the 5,000 risk, i.e. 1:2 RR). Management: at 50% of the way to target move stop to breakeven; at 80% start trailing.
- **Filters:** None shown.
- **Testable:** True — Bearish FVG: high[i] < low[i-2] on a down move (gap = high[i]..low[i-2]). IFVG long trigger: close > low[i-2] (top of gap) after the gap formed. Entry = close; SL = entry - R (R undefined on screen, e.g. below swing low); TP = entry + 2R. If high >= entry + 0.5*(TP-entry): SL = entry. If high >= entry + 0.8*(TP-entry): trail SL (trail method not specified). No discretionary exits.
- **Claimed:** None
- **Source:** [Level 2 traders plan well, but exit too early 📊|](https://www.youtube.com/watch?v=o5wq-2I6sYs) [00:08]-[00:43] example; [00:56]-[01:14] rules

### FVG retest long (contestant trade)
- **Style / TF:** intraday · 
- **Indicators / concepts:** fair value gap, retest
- **Setup:** A fair value gap formed after a move.
- **Entry:** Long on the retest of the FVG.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Rule mentioned: once the move goes fast, move stop to cost (breakeven).
- **Testable:** False — Could be coded as 3-candle FVG retest, but timeframe, SL and target were not stated; chart visual only.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 3 || Booming Bulls](https://www.youtube.com/watch?v=UjAUyTUgG-I&t=674s) [11:14]

## Support (7)
### Bitcoin bias rule: avoid longs unless breakout-consolidation-green candle
- **Style / TF:** intraday · 1d, 5m
- **Indicators / concepts:** support, breakout, consolidation, pullback
- **Setup:** BTC at daily support tested twice; bias sell.
- **Entry:** Sell on retest from above with bigger size, or on breakdown of support. Buy only after a breakout, then consolidation, then a green candle; a breakout followed by a pullback is best.
- **Stop loss:** BTC short taken had stop where a high break invalidates it (risk 6,000-6,800 on 20 lots).
- **Target:** $500-600 target stated for the planned sell.
- **Filters:** Trader's BTC short was taken before candle close and failed; he labels not waiting for the close as the mistake.
- **Testable:** False — Levels visual; buy condition (breakout->consolidation->green candle) could be approximated but lengths not specified.
- **Claimed:** None
- **Source:** [Psychology Behind My $1,40,000+ Gold & Bitcoin Trade](https://www.youtube.com/watch?v=9oGcdVP7kAI) [03:04], [20:23]-[21:23]

### Horizontal support - buy on retest of a double-touched level
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** horizontal line, support, resistance, double bottom, double top
- **Setup:** Price has reversed from the same price level at least twice (drawn as a W double bottom for support, or two equal highs for resistance).
- **Entry:** When the market comes back to that horizontal line, buy (caption 'Ispe market aayega to hum buy karenge').
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown. Horizontal line extends both left and right; horizontal ray extends only forward.
- **Testable:** True — find swing lows within tolerance tol of each other (>=2 touches) -> level L; long when low <= L*(1+tol) and price later revisits L; tol, swing lookback, stop and target undefined in video
- **Claimed:** None
- **Source:** [Learn The Tools That Real Traders Actually Use 📈](https://www.youtube.com/watch?v=Dturyxk-2mw) [00:14]-[00:39]

### Support / resistance identification by repeated rejection
- **Style / TF:** swing · 
- **Indicators / concepts:** support, resistance, demand zone, supply zone, double bottom retest
- **Setup:** Price falls to a level (100), bounces, returns to the same level and holds; this level is marked Support. Price then rallies to a higher level (200) and makes several touches without breaking above; this level is marked Resistance.
- **Entry:** Not shown; no entry trigger is drawn.
- **Stop loss:** Not shown.
- **Target:** Not shown; the drawing implies movement from support (100) toward resistance (200).
- **Filters:** None visible.
- **Testable:** True — Detect support as a price level with >=2 swing lows within a tolerance band (e.g. lows within x% of each other) and resistance as a level with >=2 swing highs that failed to close above it. Entry/exit logic would have to be added by the tester; it is not stated in the video.
- **Claimed:** None
- **Source:** [What is Demand and Supply Zone?  #trading #boomingbulls](https://www.youtube.com/watch?v=jGIOQgidfAw) [00:04]-[00:39]

### Second-test reversal at support/resistance zone with neckline-break entry
- **Style / TF:** intraday · unclear (chart toolbar shows 4h/D/W; drawn time axis is intraday)
- **Indicators / concepts:** support, resistance, reversal, double top, neckline break, avoid first-touch entry
- **Setup:** A horizontal supply/resistance zone is marked. Price rallies into it and is rejected (first reversal). Do not short this first rejection, because price may break out. Let price rise back into the zone a second time.
- **Entry:** After the second push into the zone fails, draw a horizontal line at the low of the pullback between the two tests ('ek line daalo yahan pe') and take the short trade at that line ('short wala trade maaro'). Mirror logic for buys at support.
- **Stop loss:** Above the resistance zone (position tool stop shown at the top of the zone: 'Stop: 4.00 (0.016%)').
- **Target:** Position tool target 'Target: 9.05 (0.037%)', risk/reward ratio 2.26.
- **Filters:** Take the reversal on the second test, not the first ('pehle wale reverse ... doosre wale pe lena hai').
- **Testable:** True — Approximate the zone as a prior swing high band. Short setup: swing high H1 touches zone; pullback low L1; second swing high H2 touches zone without closing above zone top; enter short when close < L1; stop = zone top (or max(H1,H2)) + buffer; target = entry - 2.26 * (stop - entry). Mirror for longs at support zone (double bottom, break above pullback high).
- **Claimed:** None
- **Source:** [Day 86: Reversal Trading Explained Simply](https://www.youtube.com/watch?v=rvCdS0Jn2Lk) [00:22-00:58]

### Pre-breakout lower high before support break
- **Style / TF:** intraday · 
- **Indicators / concepts:** support, lower high, pre-breakout, breakdown, fake breakout
- **Setup:** Downtrend making lower highs into a horizontal support; price bounces from support and forms a lower high below the previous ones.
- **Entry:** The lower high formed just before the support break is circled; implied entry point (direction and trigger not stated on screen).
- **Stop loss:** Not shown.
- **Target:** Sketch shows the breakdown continuing far below support; an alternate path shows a dip below support then a rally.
- **Filters:** None visible.
- **Testable:** False — Rules not visible. A study could flag: price within X% of a multi-touch support while a lower high forms after a bounce; measure probability of a close below support within N bars.
- **Claimed:** None
- **Source:** [Pre-Breakout Strategy #trading](https://www.youtube.com/watch?v=ibD-GOkSj70&t=54s) [00:54]

### Liquidity = level with a prior fake break
- **Style / TF:** intraday · 1h, 1d
- **Indicators / concepts:** support, resistance, liquidity, fake breakout, fake breakdown
- **Setup:** A level qualifies as liquidity only if price has once made a fake breakdown below support or fake breakout above resistance there.
- **Entry:** Not stated.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Plain S/R should be traded on higher timeframes.
- **Testable:** True — Level = swing low; flag as liquidity if a later bar closed/wicked below it and price closed back above (fake breakdown). Only definition is codable; no trade rules given.
- **Claimed:** Anyone can be profitable with S/R on higher timeframe (claim).
- **Source:** [Support & Resistance vs Liquidity | The Difference Nobody Explains](https://www.youtube.com/watch?v=JYDHLg_lmFg&t=98s) [01:38]

### Lower-timeframe trade on profit-booking at an important level
- **Style / TF:** scalping · 1m, 15m, 1h, 1d
- **Indicators / concepts:** support, resistance, liquidity, profit booking, multi-timeframe
- **Setup:** Price has made a large move from support up to an important level (next resistance); higher-timeframe holders (15m, 1h, 1d) are likely to book profits there.
- **Entry:** Not stated precisely; a 1-minute trader takes the small dip that happens at the level.
- **Stop loss:** Not stated.
- **Target:** Speaker says the small dip at the level can give a 1:10 RR on 1-minute.
- **Filters:** The level must be an important one.
- **Testable:** False — Not codable as stated: 'important level' is not defined and no entry trigger is given. Could be approximated by prior higher-timeframe swing highs, but that is not from the speaker.
- **Claimed:** 1:10 RR on a 1-minute trade at the level (claimed).
- **Source:** [How Liquidity Works Around Support & Resistance](https://www.youtube.com/watch?v=kqeMIzKY-Y8&t=30s) [00:30]

## Double Bottom (6)
### BTC zone break-and-retest long with buy bias (trendline breakout re-entry)
- **Style / TF:** intraday · 15m, 5m, 1m
- **Indicators / concepts:** double bottom, demand zone, zone breakout and retest, descending trendline breakout, inter-market bias (US stocks), risk/reward
- **Setup:** Bitcoin made a double bottom at lower levels (Monday) and then broke above an important zone (green box ~69,700-69,800) and a second zone; US stock index chart in a strong uptrend so bias is buy only ('Buy hi karna chahiye').
- **Entry:** Long near/above the broken zone on retest (Trades 1 and 2, both stopped). Final entry: long when a 5m candle breaks above a descending trendline drawn from the post-breakout highs while price holds above the green zone (~70,150).
- **Stop loss:** Below the small consolidation/retest box just under entry (~70,045 on the final trade); stop amounts shown ~$750 per position on chart tool; captions say about $4000 risk per trade.
- **Target:** Fixed RR box above entry; Trade 1 tool shows RR ~3.45; final trade closed at target ~70,905 with RR ~5.3.
- **Filters:** Trade only in direction of bias (long); bias confirmed by US stock market strength and BTC double bottom + zone break.
- **Testable:** False — Zones and trendlines are hand-drawn. Approximation: on 15m, detect double bottom then close above prior swing-high zone; on 5m go long when close > descending trendline of last 3 lower highs while low > zone top; SL = recent 5m swing low; TP = 3-5R. Requires nasdaq data for bias filter.
- **Claimed:** Two $4000 losses then a winner; booked ~$25K, net $17,840 (positions BTCUSD buy 70,212.52 -> 70,634.22 and -> 70,622.62).
- **Source:** [$17000 PROFIT LIVE on YouTube 💸🔥 #trading](https://www.youtube.com/watch?v=-cJ14d-dAb0) [00:34]-[01:37]

### Double bottom (W) neckline breakout with power candle long
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** double bottom, neckline, power candle, breakout, support
- **Setup:** Sharp fall into a low (blue support line), bounce to a peak (red horizontal neckline at the peak), fall back to the same support, then rally back toward the neckline.
- **Entry:** A large bullish candle labelled 'Power candle' closes above the red neckline; implied long entry on that breakout (no position box drawn).
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Caption stresses 'Power candle' (strong breakout candle); size threshold not given.
- **Testable:** True — Swing low L1, swing high N, swing low L2 ~= L1; long when a candle with large body closes > N. SL/TP unknown - needs audio.
- **Claimed:** None
- **Source:** [Let's learn Chart Patterns! #trading #forex](https://www.youtube.com/watch?v=_ohNDbtfoQA) [01:19]-[01:34]

### Double bottom long at second-bottom rejection
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** double bottom, W pattern, support zone, risk-reward tool
- **Setup:** Prior decline to a low (Bottom 1), bounce to a swing high, then a second decline back into the same horizontal zone (Bottom 2).
- **Entry:** Long at the close of the bullish candle that bounces from Bottom 2 inside the zone (00:13-00:15). Entry is shown at the second bottom, not on a break of the middle swing high.
- **Stop loss:** Just below the double-bottom zone / Bottom 2 low (red box bottom, 00:15-00:17).
- **Target:** Green box roughly twice the stop distance (visual estimate, about 1:2), ending above the middle swing high; marked 'Target hit' (00:22).
- **Filters:** 15-minute timeframe shown; no other filters visible.
- **Testable:** True — On 15m: find swing low L1, later swing high H between, then low L2 with abs(L2-L1) <= tol*ATR (tol undefined); trigger when a bullish candle (close > open) closes after touching the zone [min(L1,L2), max(L1,L2)]; entry = close; stop = min(L1,L2) - small buffer; target = entry + 2*(entry - stop) (approx. visual R:R).
- **Claimed:** Single example shown reaching target.
- **Source:** [Double Bottom || Chart Pattern || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=bj1KP4YzzyI) [00:09]-[00:22]

### Double-bottom retest flip long
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** double bottom, retest
- **Setup:** After closing a short, price made a double bottom at a level, moved up, then came back to retest that level.
- **Entry:** Buy after the retest holds.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None stated.
- **Testable:** False — Anecdotal single trade; level was chart-based/visual.
- **Claimed:** None
- **Source:** [Story Behind 2nd Place in the Coinbase Champions](https://www.youtube.com/watch?v=ILYNUsfqTEs&t=547s) [09:07]

### Double Bottom neckline break long
- **Style / TF:** swing · 
- **Indicators / concepts:** double bottom, neckline, breakout
- **Setup:** Downtrend, first bottom, bounce to a high (neckline), second bottom at about the same level.
- **Entry:** Long when price breaks above the neckline.
- **Stop loss:** Red box placed just below the neckline.
- **Target:** Green box above the neckline, visibly several times the stop size; exact R:R not labelled.
- **Filters:** None shown.
- **Testable:** True — Find two swing lows within x% with a swing high between; neckline = that high; buy on close > neckline; stop = neckline - k*ATR; target = entry + n*risk.
- **Claimed:** None
- **Source:** [Master the patterns. Control the risk. Let the profits follow.](https://www.youtube.com/watch?v=PKVViULXzvU) [00:17-00:32]

### Double bottom + neckline, previous-day level and 200 EMA break long (US30 5m)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** EMA 200 (close), ORB Close Lines indicator (Asia/Kolkata 16:00 setting shown), double bottom, neckline breakout, previous day close/level, 200 EMA reclaim, momentum confirmation, confluence of three confirmations, partial booking at first target, then risk-free
- **Setup:** After a sharp sell-off candle, price makes a low (about 47,500), bounces to about 47,665-47,680 and returns to make a second low in the same zone (rectangle drawn at 47,481.67-47,499.37; wick to about 47,440). Captions: 'Thursday pe double bottom deta hai, lekin main wait' - the double bottom alone is not bought.
- **Entry:** Buy only after price breaks, with momentum, above (1) the high of the range between the two bottoms (horizontal line about 47,664-47,669), (2) the previous day's level drawn as a dashed line at 47,708.32 (captions refer to the prior day's closing) and (3) the 200 EMA on the 5m chart (legend value 47,695.99). Captions: 'tootne deta hoon ... toot gaya', '200 Ema 5 Minute tooti', 'momentum chahiye', 'teen tagade'. Position tool entry drawn at 47,759.12; actual fills on the broker panel were 47,712.37 and 47,715.56 (just above the dashed level).
- **Stop loss:** Position tool stop at 47,634.00, i.e. 125.12 points (0.26%) below the drawn entry - below the neckline line (about 47,665) and under the breakout candle. Feed post after the first target: 'Trade is now Risk free' (stop moved to entry).
- **Target:** Tool first set at 1:1 (47,884.24, +125.12 points), then stretched while testing 1.4 / 1.9 / 2.0 and settled at risk/reward 1.5 (47,946.32, +187.20 points, 0.39%); caption '1:1.5 maine book'. Actual exit 47,904.15 (about +190 points from the real fills). Feed: first target for beginners to book, final target hit, then trailing the rest.
- **Filters:** Thursday 30 Oct 2025; app posts time-stamped 05:47-05:52 PM for the call and 06:23 PM for final target (app local time); 5-minute chart only.
- **Testable:** True — 5m bars. ema200 = EMA(close,200); pdc = previous session close (or the level the ORB Close Lines indicator plots). Detect double bottom: low1 = swing low after a large down bar; rebound high = neckline; low2 within ~0.05% of low1 (wick may undercut). Do not enter at low2. Entry long when a bullish bar closes above max(neckline, pdc, ema200) with range > avg range (momentum). sl = entry - 125 pts (or below neckline / breakout bar low); tp1 = entry + 1R (move sl to entry), tp2 = entry + 1.5R; optional trail after tp2.
- **Claimed:** Broker panel: Profit 3,803.70 on two US30 buy 10.00 positions (1,917.80 and 1,885.90), closed 2025.10.30 14:51:50. Single trade; no win-rate given.
- **Source:** [Let’s break down the trade logic behind my US30 trade 💹](https://www.youtube.com/watch?v=yIhczOjaoPQ) [00:52]-[01:58]

## Trap (6)
### Gold 5m short: HTF downtrend + trap at recent highs + 200 EMA confluence
- **Style / TF:** intraday · 5m, higher timeframe (unspecified)
- **Indicators / concepts:** EMA 200, trap, higher-timeframe trend, strong bearish candle confirmation
- **Setup:** Telegram 'Gold Trade Logic': market trading in a downtrend on the higher timeframe; price formed a trap at recent levels with confluence of the 200 EMA on the 5-minute timeframe.
- **Entry:** Sell after a strong bearish candle (text cut off: 'Gave a strong bearish candle ...').
- **Stop loss:** Above the trap high (red box on position tool).
- **Target:** Position tool target below; 'Target Smashed'. Trade ticket: XAUUSD sell 0.1 from 4738.829 to 4690.123 (+487.06), '380++ pips down from our entry'.
- **Filters:** Higher-timeframe downtrend required.
- **Testable:** True — HTF (e.g. 1h) close < EMA(close,200) or lower highs; on 5m: price makes a new local high (sweep of recent swing high) touching EMA200 from below, then a bearish candle with body > k*ATR closes below prior bar low -> short; SL above sweep high; TP fixed R multiple.
- **Claimed:** 380+ pips; +487.06 on 0.1 lot (screenshot).
- **Source:** [Trading Strategies That Worked this week! || Trade Logic Series](https://www.youtube.com/watch?v=8RxACTMqpkM) [02:05]-[03:11]

### Trap trading (false breakdown)
- **Style / TF:** intraday · 
- **Indicators / concepts:** trap, false breakout, liquidity
- **Setup:** Price drops into and below the shaded zone, showing its 'nature' first ('jo pehle apna nature dikhaya').
- **Entry:** When price reverses and pushes back up above the zone ('usko reverse', 'upar ghus gaya'); exact trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — support = rolling_min(low, N) of prior bars; trap_long when low < support and close > support within K bars (N, K undefined)
- **Claimed:** None
- **Source:** [Check Out The Related Video Below For The Full Video](https://www.youtube.com/watch?v=rRfTY4FR7BM) [00:39.5]-[00:44]

### Trap/sweep then 15m high break long (gold)
- **Style / TF:** intraday · 30m, 15m
- **Indicators / concepts:** trap, liquidity sweep, bullish breakout
- **Setup:** On 30m, price breaks a low (trap) and then gives a bullish breakout.
- **Entry:** Shift to 15m; buy when the 15m high breaks with a close above the level.
- **Stop loss:** Not stated; trade was stopped out.
- **Target:** Not stated.
- **Filters:** Lesson: the confirmation candle had a large upper wick (evening star formed) - avoid weak confirmation candles.
- **Testable:** True — 30m low sweep then close back above; on 15m long when close > prior swing high and upper wick < X% of range.
- **Claimed:** Loss trade.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=364s) [06:04]

### NIFTY pullback trap at previous day close
- **Style / TF:** intraday · 3m
- **Indicators / concepts:** previous day close, trap, retest
- **Setup:** Price pulls back to previous day's close, retests and traps sellers.
- **Entry:** Buy after the trap at previous day close.
- **Stop loss:** Not stated.
- **Target:** 53 points fixed; no 50% partial.
- **Filters:** None
- **Testable:** True — if low <= prev_close and close > prev_close (rejection) -> long; TP 53 pts.
- **Claimed:** ~Rs 54,000 booked.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=670s) [11:10]

### NIFTY resistance/round-number trap short
- **Style / TF:** intraday · 1d, 5m
- **Indicators / concepts:** trap, resistance, round number, gap up
- **Setup:** Daily red candle; market gaps up and reaches resistance at a round number (23,100).
- **Entry:** Wait for red candles; when price gives a closing back below (trap), short (puts).
- **Stop loss:** Not stated.
- **Target:** Not stated; he exited early and the market fell much further.
- **Filters:** Skip buying immediately after gap-up.
- **Testable:** False — Resistance level visual; approximate with round numbers (multiples of 100) and close back below after high above.
- **Claimed:** Profitable, ~80,000 mentioned for the winning day.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=ZCioXqVCP9c) [03:03]-[04:04]

### Sensex option 'trap' reversal scalp (visual only)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** two thin moving-average lines (periods not shown), trap, bull trap / failed breakout, risk-reward box
- **Setup:** On the 5m option chart: price in an uptrend, then a large green candle makes a new high and is immediately followed by a large red candle that erases it (the 'trap').
- **Entry:** Not stated. Visually, the short-position box on the 1m chart starts after the red reversal candles, near a horizontal level below the trap candle.
- **Stop loss:** Not stated. The red stop zone of the drawn box sits above entry, roughly around the top of the recent 1m candles.
- **Target:** Not stated. The blue target zone extends below entry; the tool label shows a risk/reward of about 1.4 (label partly unreadable).
- **Filters:** None visible.
- **Testable:** True — On 5m: prior_trend_up (e.g. close > MA) AND bar[-1] large green making new N-bar high AND bar[0] red with close < bar[-1].open -> short on next 1m bar; stop above trap high; target = 1.4R. Parameters are guesses from the chart, not stated.
- **Claimed:** On-screen claim '1 min me 3 lakh profit'; P&L panel shows +2,45,980 rupees.
- **Source:** [Quick scalping 🔥🔥 #trading #stockmarket](https://www.youtube.com/watch?v=KfuXlUZiMlo) [00:01]-[00:58]

## Trend Following (6)
### Gold pullback sell after breakout failure in downtrend (break of candle low)
- **Style / TF:** intraday · 1d, 5m, 1m
- **Indicators / concepts:** volume, liquidity heatmap, trend following, breakout failure, order block, fair value gap, liquidity, retest of high-volume zone, lower high
- **Setup:** Gold in a downtrend with sell bias (daily breakdown, marked supply zones/order block). Wait for a pullback up into a level where extreme seller volume previously appeared; a bullish 'lollipop' candle tempts buyers. A breakout then breakout-failure occurs at the level.
- **Entry:** Sell when price breaks the low of the failure candle (he waited for the candle to close before adding size).
- **Stop loss:** Above the pullback swing with extra space for liquidity hunts and spread; ~stated risk around 3000 on 5 lots. Do not trail tight early.
- **Target:** Initial 1:2, then hold for liquidity target (3430 gold, which was hit). Move to breakeven only after price breaks the zone / makes a new low; afterwards trail.
- **Filters:** Trade with the trend; gold works best on pullbacks, rarely on breakouts/breakdowns; around US market open; skip if price builds good action above and then directly breaks the low (would not trade, wait).
- **Testable:** False — Partially codable: downtrend (e.g. lower highs) + pullback into prior high-volume bar zone + bullish candle followed by close below its low => short; SL above pullback high + buffer; TP 2R or prior liquidity. Volume-heatmap liquidity levels and visual zones not reproducible from OHLCV.
- **Claimed:** Booked about 1.17 lakh on 40 lots and 33,000 on 10 lots on this trade (verbatim figures in captions are inconsistent).
- **Source:** [Psychology Behind My $1,40,000+ Gold & Bitcoin Trade](https://www.youtube.com/watch?v=9oGcdVP7kAI) [14:13]-[20:23]

### Gold long: buy pullback in an established uptrend on a bullish candle, ride to multiple targets
- **Style / TF:** intraday · intraday (unspecified minute TF)
- **Indicators / concepts:** trend following, demand/supply zones, bullish momentum candle entry, scaling in (two buys), multiple targets
- **Setup:** Per the on-screen 'GOLD Trade Logic': market in a clear uptrend, bullish since morning; a demand zone (teal box) holds.
- **Entry:** Enter long on a 'good green candle' (bullish momentum candle) within the uptrend; two entries posted: XAUUSD buy 0.75 and buy 1.4 (lot adds).
- **Stop loss:** Stop-loss set below entry; platform shows a Stop Loss row with -682.47 USD risk on the position.
- **Target:** Scale out at successive targets; two closes booked +1,280.72 and +445.28 USD ('Final Target Hit, book profits').
- **Filters:** Time-of-day: active from market open ('bullish since morning'); trend filter (must be clear uptrend).
- **Testable:** False — Only partially codeable and too vague to test faithfully: 'clear uptrend' + 'good green candle' are not precisely defined, and no timeframe, zone prices or stop distance are given. Would need a concrete uptrend definition (e.g. price > rising EMA) and candle rule to attempt.
- **Claimed:** On-screen P/L: +1,280.72 and +445.28 USD booked on the two closes; 'Gold Final Target Hit!!! Book profits Everyone!!'
- **Source:** [What are your thoughts on Gold? #trading](https://www.youtube.com/watch?v=h7AkxQT7Fe8) [00:49-01:00]

### Trend following with flag breakout-retest entry (diagram only)
- **Style / TF:** swing · 
- **Indicators / concepts:** trend following, flag pattern, breakout, retest, risk-reward 1:2 to 1:4
- **Setup:** Diagram shows an up-trending flag pole followed by a down-sloping channel (resistance and support lines).
- **Entry:** Diagram marks 'Entry' at the point where price breaks the flag resistance; a 'Retest' label follows the breakout.
- **Stop loss:** Not shown; risk illustrated only as ₹10 on a risk:reward bar.
- **Target:** Risk:reward bars show 1:2 (₹10 risk / ₹20 reward) and later 1:4 (₹10 / ₹40).
- **Filters:** Overlay 'Rather Hold the Trades!' contrasted with 'Scalping / Overtrading'.
- **Testable:** False — Flag channel definition, stop placement and timeframe are not shown; only the generic idea of breakout entry with 1:2-1:4 RR is visible.
- **Claimed:** None
- **Source:** [The Trading Strategy that WORKS!😉 #trading](https://www.youtube.com/watch?v=Hm9_9W7--_Q) [00:05]-[00:42]

### NIFTY option scalp in uptrend with tight cover-order stop
- **Style / TF:** scalping · 15m, 5m, 1m
- **Indicators / concepts:** two moving averages (type/length not labelled), trend following, demand zone, pullback to moving average, small stop loss, cover order
- **Setup:** NIFTY futures in a clear uptrend on 15m, price above two rising moving averages, pink demand zones marked below price at earlier consolidation bases.
- **Entry:** On the 1m option (ATM/near-ATM call) chart, buy as price holds above the moving averages after a small pullback/consolidation near 14:38; market buy around 97.85, second buy around 96.15.
- **Stop loss:** Cover-order stop about 3.6 points below entry (94.25 vs 97.85), placed under the recent 1m swing low / moving averages; later modified upward.
- **Target:** No fixed target visible; position tool target box drawn above; exits at about 103.4 and 104.4 (roughly +6 to +7 points vs ~3.6 points risk).
- **Filters:** Afternoon session (about 14:30-14:45 IST); trade in direction of higher-timeframe (15m) trend.
- **Testable:** False — Partially codable: if 15m close > MA_fast > MA_slow and rising, on 1m buy when price pulls back to the MAs and closes back up; SL = entry - ~3.5% of premium or below 1m swing low; trail stop. MA types/lengths, zone drawing rules and exit rule are not visible without audio.
- **Claimed:** Closed position shows a green (profitable) P&L; exact figure not legible.
- **Source:** [Master Scalping || How to work on small Stop loss || ~ Mayank Raj](https://www.youtube.com/watch?v=DsZ0mYyQXec) [00:19-07:56]

### Buy put option on index 1m downtrend with stop-limit entry above recent high
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving-average lines (settings not readable), trend following, stop-limit breakout entry, bracket of stop-loss and target orders
- **Setup:** NIFTY BANK index on 1m is making lower highs/lower lows under two declining lines; the ATM put option chart is rising above its own lines.
- **Entry:** Buy stop-limit on the put option just above the recent option high (shown: trigger ~169, limit ~169, qty 600).
- **Stop loss:** Sell stop-loss order placed about 10 points below entry on the option (shown ~158-159).
- **Target:** Sell-limit target about 45-50 points above entry (shown ~216); position-tool box suggests roughly 1:4+ reward to risk.
- **Filters:** Taken late in the session (~14:56 IST) on expiry-week contract; index trend direction confirmed on the side-by-side index chart.
- **Testable:** False — Partially codable: on 1m index data, if close < both MAs and lower highs, buy-stop the put at prior option bar high, SL = entry-10, TP = entry+47. Needs option OHLCV and exact MA settings, which are not visible.
- **Claimed:** The trade shown reached the target zone; day positions screen shows net loss of about -13,873 after other trades.
- **Source:** [Banknifty option scalping #trading #trading #intradaytrading #nifty #sharemarket #stockmarket](https://www.youtube.com/watch?v=wA0KpRiuMQw) [00:12]-[00:51]

### 1m index call-buying scalp with EMA 9/15 trend and support zones
- **Style / TF:** scalping · 1m, 5m
- **Indicators / concepts:** EMA 9 (close), EMA 15 (close), horizontal supply/demand zones, trendlines, trend following, pullback to EMA/zone, rising trendline support, scaling in/out, option buying
- **Setup:** Index (NIFTY/BANKNIFTY/SENSEX) trending up on 1m with price above EMA 9 and EMA 15 (EMA 9 above EMA 15), a pink demand zone or rising trendline below price; premarket zones marked on 5m.
- **Entry:** Buy ATM/near-ATM call option when price pulls back toward the EMAs / support zone or trendline and resumes up (inferred from the timing of buy orders); exact trigger not stated on screen.
- **Stop loss:** Not shown; no stop-loss orders visible (market orders only).
- **Target:** Partial and full exits as price reaches the overhead pink resistance zone or after a large green impulse candle (inferred).
- **Filters:** Trades taken in the morning session for NIFTY/BANKNIFTY and in the afternoon for SENSEX on its expiry day.
- **Testable:** True — On index 1m: trend = close > EMA9 > EMA15; entry long when low touches EMA9/EMA15 or a prior swing-high/zone and the bar closes back above EMA9; exit at the next resistance (prior swing high) or when close < EMA15. Underlying signal only; option premium behaviour not modelled. Zone placement is discretionary (assumption).
- **Claimed:** Positions page shows positive total P&L for the day; exact figure not legible.
- **Source:** [Master Scalping EP-2 || The Trade Room](https://www.youtube.com/watch?v=XurmC12Wp08) [01:01]-[18:17]

## Symmetrical Triangle (6)
### Triangle after strong trend move (continuation vs. trap)
- **Style / TF:** intraday · 
- **Indicators / concepts:** volume, symmetrical triangle, trend continuation, false breakout, consolidation after impulse
- **Setup:** Strong impulsive up-move with rising volume, followed by a converging triangle (lower highs, higher lows) on falling volume.
- **Entry:** Not shown. Drawn arrows show an upside breakout as the expected path, plus a downside break and a fake upside break as alternatives.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Not shown.
- **Testable:** False — Untestable as shown: no entry/stop/target and the speaker's conclusion about which path to trade is not visible. Triangle detection itself would be codeable (converging pivot highs/lows after a large-range move).
- **Claimed:** On-screen overlays '70%', '80% WIN RATE' (00:01-00:03) and '50%' (00:29); what they refer to is unknown without audio.
- **Source:** [What most beginners miss while following trends! #trading](https://www.youtube.com/watch?v=atK29nJL55M) [00:00]-[00:51]

### Symmetrical triangle breakdown short
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** trendlines, symmetrical triangle, lower highs and higher lows, trendline breakout, converging trendlines
- **Setup:** On the 15-minute chart price forms a symmetrical triangle: a descending trendline through at least two-three lower highs and an ascending trendline through at least two-three higher lows, converging.
- **Entry:** Enter short at the candle that breaks and closes below the ascending (lower) trendline, labelled 'Breakout + Entry'.
- **Stop loss:** Red stop-loss box placed above the entry, roughly up to the breakout zone / just above the trendline area (exact level not stated in text).
- **Target:** Green target box below entry, visibly larger than the stop box (roughly 1:2 to 1:2.5 risk-reward by box size); price reached it ('Target hit').
- **Filters:** 15-minute timeframe shown; no volume, time or trend filter visible.
- **Testable:** True — On 15m bars, find pivot highs (>=2) with descending slope and pivot lows (>=2) with ascending slope whose regression lines converge; short when close < lower trendline value; stop = max(high of breakout candle, upper trendline at entry); target = entry - 2 * (stop - entry).
- **Claimed:** Single example shown ending with 'Target hit'; no win-rate claim.
- **Source:** [Symmetrical Triangle || Chart Pattern || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=FzUW08AGYqA) [00:22]-[00:39]

### Symmetrical (converging) triangle breakout, SBI 1m example
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** trendlines, symmetrical triangle, ascending triangle, descending triangle, breakout, fake breakout
- **Setup:** Price contracts between a falling upper trendline (lower highs) and a rising lower trendline (higher lows), with several touches of each line (about 3-4 in the SBI example). Swings get smaller toward the apex.
- **Entry:** Breakout candle closing beyond the trendline near the apex (upside in both the drawing and the SBI example). The exact trigger (close vs retest) is not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; in the SBI example price rallied well above the breakout.
- **Filters:** Captions warn there are many fake breakouts; how he filters them is not visible.
- **Testable:** True — Fit lines to the last k swing highs (negative slope) and swing lows (positive slope), each with >=3 touches; when close > upper line value, go long (or short on close < lower line). Stop and target are undefined in the video and must be chosen.
- **Claimed:** None
- **Source:** [Let's Master Triangle Patterns 📊 #trading](https://www.youtube.com/watch?v=jhxQSEsud04) [00:35]-[01:07]

### Symmetrical triangle breakout (NIFTY 5m)
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** trendlines, symmetrical triangle, converging trendlines, breakout, lower highs and higher lows
- **Setup:** Price makes lower highs and higher lows so a falling upper trendline and a rising lower trendline converge (drawn triangle, swings getting smaller toward the apex).
- **Entry:** Buy when a candle breaks and closes above the falling upper trendline (arrow drawn at breakout point near apex); on 13 Sep 2023 entry was around 20022 on NIFTY 5m, executed via a NIFTY 19900 CE call option.
- **Stop loss:** Below the breakout area / back inside the triangle; position tool shows stop 29.70 points (0.15%) below entry (about 19992).
- **Target:** Position tool target 52.35 points (0.26%) above entry (about 20077); reward:risk roughly 1.76-1.98 as displayed.
- **Filters:** Not stated on screen (audio pending). A bearish variant (break below the rising lower line) is sketched with a down arrow at 07:13.
- **Testable:** True — Detect >=2 lower swing highs and >=2 higher swing lows on 5m within a window; fit lines through highs and lows; slopes opposite sign; long when close > upper line value at that bar; stop = entry - 0.15% (or below last swing low inside triangle); target = entry + 0.26% (~1.75R). Swing/trendline fitting parameters are not specified in video.
- **Claimed:** Single live trade 13 Sep 2023: NIFTY 14 Sep 19900 CE avg ~150.78, P&L shown +Rs 1,03,492 and later about +Rs 2.71 lakh.
- **Source:** [Symmetrical Triangle Breakout || Technical Setup || Live Trading || Booming Bulls](https://www.youtube.com/watch?v=OoilOgjzUdQ) [03:35-06:23]

### Triangle breakout with retest (diagram)
- **Style / TF:** swing · 
- **Indicators / concepts:** trendlines, symmetrical triangle, breakout, retest
- **Setup:** Price contracts inside a symmetrical triangle (converging trendlines), then breaks out upward.
- **Entry:** Diagram marks the 'Retest' of the broken upper trendline with an arrow; exact entry rule not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; diagram only shows price continuing higher after the retest.
- **Filters:** None shown.
- **Testable:** False — Trendline/triangle drawing and entry/stop rules are visual only and not stated; audio needed.
- **Claimed:** None
- **Source:** [Traders Mindset? || Psychology Series || Episode - 2 || Anish Singh Thakur](https://www.youtube.com/watch?v=zRW8nL1Sjtc) [05:24]-[06:05]

### Futures triangle breakout up -> short ATM put from put-chart supply zone
- **Style / TF:** scalping · 15m (futures), short intraday (put chart, exact TF not readable)
- **Indicators / concepts:** two moving-average lines on the put chart (type/length not visible), symmetrical triangle, supply zone, demand zone, breakout, trendline break, option selling
- **Setup:** BANKNIFTY futures 15m consolidating inside a symmetrical triangle with marked resistance and support zones. A strong green candle breaks above the upper trendline and resistance zone (00:00-00:09).
- **Entry:** Sell the near-the-money put (46900 PE) at about 386.95 inside a pink supply zone on the put chart, just below the falling MA lines (00:10-00:12). Exact trigger candle is not stated.
- **Stop loss:** Buy StopLimit about 4.10 points above entry (shown 'Stop: 4.10 (1.06%)'), with an order at about 390.65-391.05, above the supply zone.
- **Target:** Buy Limit at about 336.75 ('Target: 50.20 (12.97%)'), R:R 12.24 shown. Trade closed at about 342.4, 'Closed P&L 44.55, R:R 10.87'.
- **Filters:** Morning session ('LIVE MORNING SCALPING' banner). Other filters not visible.
- **Testable:** False — Partially codable on futures OHLCV: detect a 15m symmetrical triangle (converging highs and lows) and a close above the upper trendline, then short the put. Option-premium supply zones and the put chart need option OHLCV, and the exact entry trigger is unknown without audio.
- **Claimed:** Single trade: about +43,299 open P&L at peak, closed 44.55 points per unit (R:R 10.87). Day total Rs 69,015 shown in the positions screen.
- **Source:** [Banknifty quick scalp 🔥🔥 #trading #sharemarket #banknifty #nifty #trading #trader](https://www.youtube.com/watch?v=THb4ftp53LA&t=0s) [00:00]

## Liquidity Level (6)
### Equal-lows liquidity sweep then bullish candle long (gold)
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity level, equal lows, liquidity sweep / stop hunt, order block, retest, pre-planned trade
- **Setup:** After a rally, price ranges with several equal lows forming a horizontal liquidity level; a lower order block zone is marked below that level. Plan is written in advance: only act if price breaks down, takes the liquidity of the recent lows, then bounces from the lower order block.
- **Entry:** After price wicks below the liquidity level (sweep) and a green candle forms back above/at the level, buy ('yahaan pe green candle banaya'); a retest entry is also mentioned ('isi ... pe meri entry', 'retest').
- **Stop loss:** Below the low of the sweep wick (examples: stop 5.4 pts (0.13%), 8.7 pts (0.21%)).
- **Target:** Higher; examples shown: RR 1.0 (target 9.7), RR 1.85 (target 16.7, 0.39%), RR 4.13 (target 22.4). No fixed target rule visible.
- **Filters:** Trade only the pre-planned scenario (sweep + bounce from lower order block); sellers at the highs failed to push price lower before the setup ('lekin market nahi ja raha tha neeche').
- **Testable:** True — level = min of >=3 swing lows within tolerance (e.g. 0.05%) over last N bars; sweep = bar low < level and close > level (or next bar green and closes > level); optional: sweep low within an OB zone (last bearish candle before the prior impulse up); entry = close of the green candle; SL = sweep low - buffer; TP = 2R (examples ranged 1R-4R).
- **Claimed:** Target hit live; position tool examples RR 1.85 and 4.13. Caption mentions '20 lakh' and '30 lakh' (context unclear).
- **Source:** [Plan The Trade, Wait For Sweep, Execute Clean 📊](https://www.youtube.com/watch?v=eDRkPNVESR0) [00:17]-[01:02]

### Equal-highs liquidity level sweep then drop (illustrative)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** horizontal level, liquidity level, equal highs, liquidity sweep, price action
- **Setup:** Horizontal resistance level with multiple prior touches (equal highs) marked as a liquidity pool ('Sell = Liquidity').
- **Entry:** Not stated; chart only shows price spiking above the multi-touch high and then falling sharply.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Use 'important levels' plus price action; full criteria deferred to the full masterclass video.
- **Testable:** False — Only illustrative: detect >=3 swing highs within a small tolerance on 15m; flag a bar whose high exceeds that level and closes back below it as a possible sweep-short. Entry/stop/target rules not given, so not a complete testable strategy.
- **Claimed:** None
- **Source:** [Check the related video below for the full video 👇#trading](https://www.youtube.com/watch?v=gJ1JJI-5WOs) [00:29]-[00:53]

### Weekly breakout-origin level as liquidity target and reaction zone
- **Style / TF:** positional · 1w, 1d
- **Indicators / concepts:** liquidity level, breakout origin, horizontal level, liquidity taken then reaction
- **Setup:** On the weekly chart, mark a horizontal line at the start (base) of the strong impulsive weekly move that began the rally. After a large decline, price returning to this line is treated as the market taking that liquidity (big players' destination reached).
- **Entry:** Not stated explicitly; speaker only says a big reaction was expected from this liquidity level (shown as an upward bounce).
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Speaker suggests judging the reaction on the daily chart, where it appears as strong momentum, rather than on the weekly where it looks small.
- **Testable:** False — Could be approximated: level = open/low of first bar of a large weekly impulse leg; flag when weekly low touches the level after a >25% decline and check daily momentum afterwards. Entry/exit rules not stated, so not a complete testable strategy.
- **Claimed:** None
- **Source:** [Gold’s 1-Week Liquidity Level 👀](https://www.youtube.com/watch?v=-0UUvhoc-Z0) [00:00]-[00:53]

### Daily-open liquidity sweep on 1m (XAUUSD)
- **Style / TF:** intraday · 1d, 1m
- **Indicators / concepts:** liquidity level, daily open, liquidity sweep, previous/current day high-low
- **Setup:** Mark the current daily candle's open price as a liquidity level on the daily chart (along with the day's high and low and a level labelled 'destiny'). Price trades above the open on the lower timeframe.
- **Entry:** Not stated on screen. Drawing shows price dipping slightly below the daily-open line and turning back up; 1m chart shows wicks into the line followed by a bounce (implied long after the sweep).
- **Stop loss:** Not shown.
- **Target:** Not shown; a level labelled 'destiny' near 4,019-4,023 and the day high near 4,040 are marked above price.
- **Filters:** None visible.
- **Testable:** True — On 1m bars: daily_open = first open of the session; signal long when low < daily_open and close > daily_open (sweep and reclaim). SL/TP unknown; could test SL below sweep low, TP at prior intraday high. Needs audio to confirm direction rules.
- **Claimed:** None
- **Source:** [How To Mark Perfect Liquidity Levels 🎯](https://www.youtube.com/watch?v=2ZhQndoS9kA) [01:40]-[03:10]

### Trend-change level as best liquidity level; low sweep, reclaim, retest toward upper level
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity level, trend change level, liquidity sweep, retest, swing high levels
- **Setup:** Mark the best level at the point where the trend changed (the top before the sharp fall), as stated in audio. Levels at minor swing highs inside a sharp fall and at successive lower highs in a choppy decline are shown as 'Bad'. Price then bases and wicks below a prior low (circled).
- **Entry:** Not stated in audio; visually a tick mark is drawn where price breaks above the middle horizontal level and retests it.
- **Stop loss:** Not stated; speaker only says one or two stop-losses being hit does not matter.
- **Target:** Arrow drawn from the retest up to the upper horizontal level (swing high / trend-change level before the fall).
- **Filters:** None stated.
- **Testable:** False — Could be approximated: trend-change level = last swing high before a sharp down leg; after a sweep below a swing low with close back above, enter on first retest of the nearest broken lower-high level; target the trend-change level. Entry/stop are inferred from drawings, not stated rules.
- **Claimed:** None
- **Source:** [How To Find liquidity levels](https://www.youtube.com/watch?v=PtjlcknKCFs) [00:06]-[01:41]

### Wait-and-read at liquidity level
- **Style / TF:** scalping · 1m, 5m
- **Indicators / concepts:** liquidity level, candle reading, overtrading
- **Setup:** A liquidity level is marked on the chart (shown as a prior low that price returns to).
- **Entry:** Do not enter on the first touch. Watch the next 5 one-minute candles (5-minute candles for large 1h/1w levels) and read the candle where the level failed or where the move began; trade only clear pinpoint setups.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Level size decides candle timeframe: small level -> 1m candles; big 1h/1w level -> 5m candles; 1h level -> 5-10 one-minute candles (stated inconsistently).
- **Testable:** False — Entry pattern ('a certain type of fight' in candles) is not defined; only the waiting rule (skip first touch, observe 5 bars) could be coded.
- **Claimed:** Doing this for a month will stop overtrading on liquidity.
- **Source:** [Liquidity Overtraders, Listen to This](https://www.youtube.com/watch?v=nnePGHkuNvY&t=25s) [00:25]

## Consolidation (6)
### Daily consolidation above 200 EMA - upside breakout (Bharti Airtel example)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** EMA 200, EMA 9, consolidation, horizontal support/resistance, rounding bottom / cup drawing, breakout
- **Setup:** Daily chart: after a sharp fall from ~581.50, price forms a tight sideways range between drawn levels ~520.15 and ~530.10, just above the rising EMA 200 (~517.8).
- **Entry:** Not stated on screen; drawn arrow implies an upside move out of the range above ~530.
- **Stop loss:** Not stated; nearest drawn level below the range is ~520.15, with another at ~506.40.
- **Target:** Not stated; drawn arrow points toward the prior high area ~581.50.
- **Filters:** Price above EMA 200 on daily.
- **Testable:** True — daily: ema200 rising and close > ema200; range = max(high,N)-min(low,N) small (e.g. N=10, range/close < 3%); buy when close > max(high of range); stop below range low; target prior swing high. Thresholds are assumptions, not shown.
- **Claimed:** None
- **Source:** [VWAP New Settings || Post Market Analysis || Anish Singh Thakur](https://www.youtube.com/watch?v=ffnjYy6HYZE) [04:22]-[05:12]

### Range breakout to value-area / intraday level targets (gold)
- **Style / TF:** intraday · 
- **Indicators / concepts:** Volume Profile (POC, VAH, VAL), consolidation, draw on liquidity, order block
- **Setup:** Gold consolidating ~3 weeks on an order block near the volume-profile POC. Move away from POC is expected toward value area high or low (draw on liquidity).
- **Entry:** Long above 4224; short below 4068 (range break).
- **Stop loss:** Not stated.
- **Target:** Above 4224: 4256 then 4314. Below 4068: 4017, then VAL 3974, then 3939.
- **Filters:** Breakout direction after long consolidation treated as the real direction; speaker leans bullish (two holds at value area low).
- **Testable:** True — compute rolling volume profile over consolidation; long on close > range_high, targets at next HVN/levels; short on close < range_low.
- **Claimed:** None
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=61s) [01:01]

### Consolidation breakdown and retest short (gold 5m)
- **Style / TF:** intraday · 5m, higher timeframe (unspecified)
- **Indicators / concepts:** horizontal level, rectangle (consolidation box), risk/reward position tool, consolidation, breakdown, retest, multi-timeframe level, trailing stop
- **Setup:** Higher-timeframe horizontal level broken to the downside; on 5m price consolidates in a box, then closes below the box.
- **Entry:** Short when price pulls back to retest the broken box/level from below (entry shown near 4,334.6).
- **Stop loss:** Above entry in the red zone of the position tool; exact level not readable.
- **Target:** Position tool set at Risk/Reward 3 (1:3); presenter trails with the 'blue' line and booked manually before the full target.
- **Filters:** Timeframe selected 5 minutes after checking a higher timeframe; trade open time shown Sep 22, 8:41 PM.
- **Testable:** True — On 5m OHLCV: detect range box = N bars with (max(high)-min(low)) < k*ATR; breakdown = close < box_low; then wait for a bar whose high >= box_low and close < box_low (retest) -> short at close; stop = box_high or retest swing high (assumption); target = entry - 3*(stop-entry); optional trail stop to prior swing high. Optional filter: price below a higher-timeframe level.
- **Claimed:** Title claims $11,000+ booked; final P&L shown about +11,232.50; peak floating about +17,079.50.
- **Source:** [Booked $11,000+ Live After Target Hit ✅ #trading](https://www.youtube.com/watch?v=Mnc2fAammOo) [00:08]-[00:58]

### Pullback to value-area low (VAL) of prior consolidation
- **Style / TF:** swing · 1d
- **Indicators / concepts:** Volume profile (VAL), Fibonacci, consolidation, value area low, support, resistance, pullback, order block (garbled audio)
- **Setup:** Price consolidated in a range, broke up and rallied, then pulled back to the top/low area of that consolidation (marked as a box and 'VAL').
- **Entry:** Not stated. Drawing implies a long expectation at the VAL / consolidation area (caption 'yahan se market usually'); garbled audio at [00:12-00:17] seems to mention an order block or support here and price going up from it.
- **Stop loss:** Not shown or said.
- **Target:** Drawn arrow points back up to the recent swing high (horizontal line at the top of the profile).
- **Filters:** Captions mention Fibonacci and resistance as confluence; details neither drawn nor audible.
- **Testable:** True — Approximate VAL from OHLCV volume profile of the prior consolidation window (70% value area). Long when price returns to VAL after a breakout above that range; target = post-breakout swing high. Stop not given by video.
- **Claimed:** None
- **Source:** [Check the related video below for the full Technical Analysis Masterclass 👇](https://www.youtube.com/watch?v=qHXvKjr9APE) [00:11]-[00:35]

### Long consolidation range breakout with volume
- **Style / TF:** swing · 1d
- **Indicators / concepts:** Volume, consolidation, range breakout, volume confirmation, pre-defined stop
- **Setup:** Stock in a tight sideways range for 2-3 months (example range 100-110), drawn with horizontal lines at range high and low.
- **Entry:** Caption fragments: price closes ('close deta') above the range with volume ('volume ke sath') -> buy. Exact wording not fully visible.
- **Stop loss:** Decide the loss before entry ('entry se ... decide kar lo ... kitna loss'); exact placement not shown.
- **Target:** Not shown; caption 'hold kar' suggests holding after breakout.
- **Filters:** Long consolidation duration (2-3 months); volume on breakout.
- **Testable:** True — On daily bars: rng_hi = max(high, 40-60 bars), rng_lo = min(low, same); require (rng_hi - rng_lo)/rng_lo <= 0.10; signal when close > rng_hi and volume > SMA(volume,20)*k (k not stated). Stop below range or fixed risk (not stated).
- **Claimed:** None
- **Source:** [How Do I Identify Entries Before the Big Move Happens?](https://www.youtube.com/watch?v=SQfaD2WdKi4) [00:16]-[00:51]

### Range after sharp fall: sweep of range support then move up (visual only)
- **Style / TF:** swing · 1d, 1m
- **Indicators / concepts:** consolidation, range high/low, liquidity sweep, support/resistance
- **Setup:** Sharp fall followed by sideways consolidation on the daily chart; mark range high (R) and range low (S).
- **Entry:** Not stated in audio; drawing shows price wicking below S and hooking back above it before the upward arrow. Board note 'S - 1m' suggests the support reaction is watched on the 1-minute chart.
- **Stop loss:** Not stated; silver example position tool shows a stop of about 0.08 (0.133%).
- **Target:** Curved arrow drawn above R toward an RR label (partly legible); silver example target about 0.137 (0.228%), RR about 1.71.
- **Filters:** Board note '1D tf' for the range; 'S - 1m' for the lower timeframe.
- **Testable:** False — Could be approximated: after a large down daily candle, detect an N-day range; signal when a bar's low breaks the range low and closes back inside; target range high. Sequence inferred from drawings only, not confirmed rules.
- **Claimed:** Speaker says consolidation gives a very nice result (no figures).
- **Source:** [The Best Consolidation Trading Strategy](https://www.youtube.com/watch?v=cIJgPj7Dhtc) [00:10]-[00:41]

## Directional Bias (5)
### Range-position reversal bias (Step 3 of 5-step entry)
- **Style / TF:** intraday · 
- **Indicators / concepts:** ATR, directional bias, range high/low, reversal, breakout trading
- **Setup:** Combine points 1 and 2 of the series (not shown in this video) to locate price within a range.
- **Entry:** Not given; this step only fixes direction: near top of range expecting reversal = bearish bias (sell); near bottom of range expecting reversal = bullish bias (buy). With ATR context and breakout trading at the lower range, bias is bullish.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Trade only in the direction of the defined bias.
- **Testable:** False — Range definition and points 1-2 come from other episodes; the ATR/breakout condition is only partly captioned. Possible approximation: position = (close - rangeLow)/(rangeHigh - rangeLow); bias = bearish if position > 0.8 and reversal candle, bullish if position < 0.2 and reversal candle.
- **Claimed:** None
- **Source:** [Before taking any entry, you need a clear Bias!](https://www.youtube.com/watch?v=2IRxYnfbQaI) [00:35-00:55]

### Gold sell-bias short from supply zone / descending trendline
- **Style / TF:** intraday · 30m, 15m, 5m
- **Indicators / concepts:** directional bias, supply zone, descending trendline, fixed risk/reward, news calendar check
- **Setup:** Sell bias for the day (label 'BIAS- sell'); a red supply zone above price, and for the final trade a descending blue trendline drawn from higher highs above price.
- **Entry:** Short as price rallies into the red supply zone / beneath the descending trendline after an up-leg; exact trigger candle not visible.
- **Stop loss:** Above the supply zone / recent high; final trade stop 5.08 points (about 0.102%).
- **Target:** Fixed target below; final trade target 12.01 points (about 0.241%), risk/reward 2.36.
- **Filters:** Economic calendar checked (FOMC minutes, US GDP, Core PCE, PMIs that week); daily/higher-timeframe candles reviewed; relation to entries not stated on screen.
- **Testable:** False — Partially codable: bias = short only; supply zone = base of prior sharp drop; enter short when price returns into zone below a descending trendline; SL = zone high, TP = 2.36R. Bias selection and zone drawing are discretionary and not explained on screen.
- **Claimed:** Three stop losses then one winner; title says the day was 'turned around in a single candle'. Final position shows closed P&L 12.01 points.
- **Source:** [Turned the day around in a single candle🎯🚀#Gold #trading](https://www.youtube.com/watch?v=m9YZ3kVACUE) [00:00-01:01]

### V-recovery into prior supply zone (bias framing)
- **Style / TF:** intraday · 
- **Indicators / concepts:** trendline, directional bias, V-shaped recovery, supply zone, rising trendline, price action
- **Setup:** After a sharp drop and V-shaped recovery along a rising trendline, mark the zone where the drop began (purple box); price is rallying back toward it.
- **Entry:** Not stated; the point where the rally reaches the purple zone is circled and annotated 'RN'.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Form a bias before trading; avoid overtrading (caption).
- **Testable:** False — Only the visual framing is shown (zone at drop origin, rising trendline, circled reaction point); direction of trade at the zone, entry, stop and target are not stated, so it cannot be coded without assumptions.
- **Claimed:** None
- **Source:** [Trading becomes simpler when your bias is clear! #trading](https://www.youtube.com/watch?v=nVLPvCik6M8) [00:00]-[00:36]

### Gold bias-first short from an 'important point' (on-chart checklist)
- **Style / TF:** intraday · 15m, 30m
- **Indicators / concepts:** directional bias, important point / key level entry, multi-timeframe (MTF) check, risk-reward box
- **Setup:** Written on the chart: step 1 'CLEAR BIAS - SELL' (decide direction first). The chart shows an earlier rising blue channel that has rolled over, with horizontal red lines drawn above price.
- **Entry:** Written on the chart: step 2 'ENTRY - imp point' (enter at an important point/level); a red horizontal zone is drawn at the level where the short box starts. Mobile terminal shows XAUUSD sells at 4933.63 and 4933.30.
- **Stop loss:** Not stated in text; the short-position tool shows a small red stop zone above entry (exact level not legible).
- **Target:** Not stated in text; positions shown at 4922.50 (about 11 dollars below entry). A position-tool label appears to read 'Risk/Reward Ratio: 4.76' (blurred).
- **Filters:** Chart note 'buy? sell? MTF - 15 Mins-30 Mins' - direction question resolved on the 15-minute and 30-minute timeframes.
- **Testable:** False — Not codable from frames: how bias is determined and what qualifies as an 'imp point' are not defined on screen; only the checklist headings and one trade example are visible.
- **Claimed:** Overlay: '$10,000 Booked Live with 10000+ Viewers'; terminal shows profit 10,965.00 on two 5-lot XAUUSD sells; second terminal shows five open positions at +968.31, +802.28, +1,810.97, +467.40, +742.25 USD.
- **Source:** [Back from Vacation and Back to Back targets on YouTube Live and Telegram channel🎯💯 #trading](https://www.youtube.com/watch?v=NYny0tYlKpQ&t=21s) [00:21]

### HTF-bias + FVG sell on gold (smart-money price action)
- **Style / TF:** intraday · 1m, 15m, 30m
- **Indicators / concepts:** directional bias, fair value gap, important point / point of interest, lower highs, lower lows, risk-reward box
- **Setup:** Determine a clear directional bias on the higher time frame (15-30 min); here the bias is SELL. Price must leave a Fair Value Gap (imbalance) and form an 'important point' to trade from.
- **Entry:** Enter short at the important point / FVG in the direction of bias after price shows lower highs on the lower (1-min) time frame; marked 'sell' on chart (exact trigger not legible).
- **Stop loss:** Above the entry zone; shown as a red risk box on the trade tool (exact price not legible).
- **Target:** Downside target drawn with the position tool; risk-reward ratio displayed ~3.4-3.6.
- **Filters:** Higher-time-frame bias (15m/30m) must align with the lower-time-frame entry; FVG must be present.
- **Testable:** False — Concept codeable (detect FVG + HTF trend + lower highs), but exact entry/stop/target levels are only shown visually, not stated, so not reproducible from this short alone.
- **Claimed:** On-screen results: two XAUUSD sells booked +$965 and +$400; balance $10,965; title claims '10000+ made in Gold Live'.
- **Source:** [10000+ made in Gold Live on YouTube #goldtrading #forex](https://www.youtube.com/watch?v=rOex8K6oxpI) [00:00]-[01:01]

## Area Of Interest (5)
### Breakout and retest of AOI with power candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** area of interest, pullback, consolidation below resistance, breakout, retest, power candle, buy higher sell lower
- **Setup:** Price stays below the resistance AOI (hatched zone) (audio: price always remains below your AOI), tests it, then makes either a pullback or a small consolidation just below the zone (audio: 'a pullback, or a little consolidation').
- **Entry:** Then a break of the zone is needed by a power candle (audio: 'we need a break of this candle ... which candle? a power one ... here'); entry is marked after the break, near a retest mark just above the zone (caption 'toh yahan pe tumhari entry').
- **Stop loss:** Not stated.
- **Target:** Not stated; drawing shows price rallying well above the zone.
- **Filters:** Breakout candle must be a power (large-body) candle. Mirror for sells ('Sell Lower').
- **Testable:** True — zone_top = prior swing high (or PDH); require >=1 earlier touch with closes below zone_top; then a pullback (low drops >= x*ATR below zone_top) or a consolidation of n bars with high < zone_top and small range; trigger = bullish candle with close > zone_top and body/range >= x and range >= k*ATR; entry on retest: low <= zone_top + tol and close > zone_top within m bars, or at close of power candle. Stop/target free parameters.
- **Claimed:** None
- **Source:** [Day 90: Breakout Trader Vs Reversal Trader](https://www.youtube.com/watch?v=9MontuYKzR4&t=9s) [00:09]

### Reversal at AOI after liquidity sweep / rejection candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** area of interest, liquidity sweep, trap, rejection candle, buy low sell high
- **Setup:** Price falls in a zigzag down into a support AOI (hatched zone).
- **Entry:** Wait for a good rejection candle at the AOI (captions 'rejection candle milti badhiya wali chahe toh perfectly'); the market may also print candles wicking slightly below the zone (caption 'chahe toh thoda sa market ek aisi candle') before green candles push back up.
- **Stop loss:** Not stated.
- **Target:** Not stated; drawing shows green power candles moving up away from the zone.
- **Filters:** Mirror for sells at a resistance AOI ('Sell High').
- **Testable:** True — zone = support level (e.g. prior swing low / PDL); prior trend down (e.g. lower highs over n bars); trigger = candle with low < zone_bottom (sweep) or low within zone, close > zone_bottom, lower_wick >= 2*body (rejection); enter long at close. Stop/target free parameters.
- **Claimed:** None
- **Source:** [Day 90: Breakout Trader Vs Reversal Trader](https://www.youtube.com/watch?v=9MontuYKzR4&t=53s) [00:53]

### Third-touch bounce at area of interest with fixed R-multiple target
- **Style / TF:** intraday · 
- **Indicators / concepts:** area of interest, support zone, multiple touches, risk-reward ratio
- **Setup:** Price drops sharply into a drawn area of interest (green zone), bounces (1st bump), returns and bounces again (2nd bump).
- **Entry:** On the 3rd touch of the zone a good candle forms (boxed candle in the sketch); entry appears to be at that candle.
- **Stop loss:** Below the area of interest (marked 'SL' under the zone); example distance 10 rupees.
- **Target:** Hold the winner to 2x the stop (20 rupees = 1:2) or 3x (30 rupees = 1:3).
- **Filters:** None visible.
- **Testable:** True — zone = rolling support (e.g. cluster of swing lows within tol); count touches; on 3rd touch, if bullish candle closes above zone -> long at close; SL = zone_low - buffer; TP = entry + 2*(entry-SL) or 3*(entry-SL). Zone definition is an assumption (only a sketch shown).
- **Claimed:** None
- **Source:** [Day 81: Risk Reward Ratio Explained](https://www.youtube.com/watch?v=ACDCE1omCGQ) [00:35]-[00:54]

### Area of interest + reaction candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** area of interest, triple top / triple bottom, order block, session high/low, previous day high/low, current day high/low, power candle, engulfing candle, pin bar, LPR / HPR candle, boring candle / doji
- **Setup:** Do not enter anywhere; wait until price reaches an area of interest: a triple top/bottom level, an order block, or a session high/low (current day high/low or previous day high/low). Session H/L is the type the speaker calls important.
- **Entry:** Wait for a reaction candle at the AOI: a power candle (engulfing / big green body showing power of bulls) or a pin bar with a long lower wick (LPR candle; HPR is named as the counterpart). Boring candles (doji and similar) are useless and not a reaction.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Only act at an AOI; ignore doji / boring candles. Speaker says the wait-for-level rule applies whether trading a system or discretionary.
- **Testable:** True — AOI = PDH/PDL or running CDH/CDL (optionally triple-top/bottom levels via swing detection, order blocks need extra logic). Touch: low <= level+tol (support) or high >= level-tol (resistance). Bullish reaction at support: power candle = close>open, body/range >= x, or bullish engulfing (close>prev open and open<prev close with prev bearish); LPR pin bar = lower_wick >= 2*body and close in upper third. Mirror for resistance (HPR = long upper wick). Reject doji: body/range < 0.1. Stop/target are free parameters (not given).
- **Claimed:** None
- **Source:** [Day 91: Area Of Interest And Reaction Candle Explained](https://www.youtube.com/watch?v=fBbwDhtER9c&t=13s) [00:13]

### Day-high trap short at higher-timeframe AOI (gold)
- **Style / TF:** intraday · 30m, 5m
- **Indicators / concepts:** area of interest, supply zone, current day high, liquidity trap / false breakout, bearish confirmation candle, pyramiding
- **Setup:** Mark an Area of Interest (supply zone) on the 30-minute chart at prior highs. Price rallies back into that AOI.
- **Entry:** On the 5-minute chart price breaks above the current day high (the 'trap'), then a strong bearish candle closes back below the day high; short on that confirmation ('Entry activated'). A second short ('Quantity Added') was placed after price pulled back up into the same zone following a first drop.
- **Stop loss:** Shown as a red risk box above the trap high; exact level not stated.
- **Target:** Drawn target box below; result labelled 'Main Entry: 1:2 RRR, Pyramid Entry: 1:4 RRR'. Telegram post says final target hit, 100+ pips down from entry.
- **Filters:** Trade only when the day-high trap occurs inside the higher-timeframe AOI. Times on chart ~09:15-10:45 (chart time zone not stated).
- **Testable:** True — On 30m: AOI = zone around prior swing highs (zone width undefined). On 5m: day_high = max(high since session open, excluding current bar); trap = high > day_high and price within AOI; trigger = bearish candle (close < open, large body, close < day_high) within N bars of trap; entry short at close; stop = trap_high (+buffer); target = entry - 2*(stop-entry); optional add-on short on retest of the zone with target at the same level (giving ~1:4 on the add).
- **Claimed:** Example trade: main entry 1:2 RR, pyramid entry 1:4 RR; +950.75 and +2,105.22 on two XAUUSD sells; '100++ pips down from our entry'.
- **Source:** [Learn #trading gold & forex for free](https://www.youtube.com/watch?v=kqmxKmvu2Iw) [00:10]-[01:09], logic recap [01:36]-[01:41]

## Downtrend (5)
### Short at descending trendline retest in a downtrend (BTC)
- **Style / TF:** intraday · 
- **Indicators / concepts:** downtrend, descending trendline, lower highs, pullback to trendline, sell high
- **Setup:** BTC in an intraday downtrend (series of lower highs); a sharp V-shaped bounce after a sell-off rallies back up to a descending trendline drawn across the prior highs.
- **Entry:** Sell near the descending trendline after the bounce (chart shows short open at about 58,938.92). Exact trigger not visible/audible.
- **Stop loss:** A red risk zone is visible above entry on the position tool; exact level not readable. Caption fragments suggest the trade is cut ('kaat denge') if it goes wrong.
- **Target:** Take-profit placed below and moved lower during the trade (about 58,463 then 58,312). Caption suggests roughly 3,000 gained against about 1,000 risked (about 1:3) - unconfirmed.
- **Filters:** Trend must be down ('jab trend down').
- **Testable:** False — Approximation only: downtrend = consecutive lower swing highs; fit line through last two swing highs; short when a bar's high touches the line and closes below it; SL above the line/swing high; TP = 3R. Trendline drawing is discretionary and timeframe/stop not shown, so not reliably codable as shown.
- **Claimed:** Open P/L shown about +1,900 to +2,880 USD on the BTC short; 'Target hit live on YouTube'.
- **Source:** [Start Trading Crypto Today in India! #crypto #trading](https://www.youtube.com/watch?v=onN2asYWGuw) [00:05]-[00:54]

### Futures support-trendline break -> short call below 1m support zone
- **Style / TF:** scalping · 5m (futures), 5m and 1m (call option)
- **Indicators / concepts:** two moving-average lines (type/length not visible), downtrend, trendline break, support zone break, option selling, trailing stop
- **Setup:** BANKNIFTY futures 5m: lower highs below falling MA lines, sideways base sitting on a rising trendline. Price closes below the trendline (00:00-00:27).
- **Entry:** Sell the 46400 CE (900 qty) at about 544.45 after the futures trendline break, with call price below its MA lines (00:06). The 1m call chart shows the position held as price breaks below a pink support zone at about 540 and a falling trendline (00:30-00:43).
- **Stop loss:** Buy StopLimit about 8 points above entry (about 552.9). Position tool shows 'Stop: 8.00 (1.10%)' on 1m (00:31) and 'Stop 8.65 (1.58%)' on 5m (00:07). Later the stop is moved down to about 538.15, below entry (00:45).
- **Target:** Buy Limit at about 496.6. 'Target: 50.35 (9.21%)', R:R about 8.39.
- **Filters:** Morning session ('LIVE MORNING SCALPING'). Trade taken with the futures downtrend.
- **Testable:** False — Futures part is codable: 5m close below a rising trendline drawn from swing lows while close < falling MAs -> bearish signal. The option leg (short ATM call, stop about 8 points, target about 50 points) needs option premium data, and the MA settings are unknown.
- **Claimed:** Single trade: open P&L about +45,413 at 00:46. Order list shows fills at 546.95, 550.25, 541.96, 505.50, 496.60.
- **Source:** [Banknifty quick scalping 🔥🔥 #trading #banknifty #intradaytrading #nifty](https://www.youtube.com/watch?v=6szBtz2DHho&t=0s) [00:00]

### Put buy in 5m futures downtrend below moving averages (visual only)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** two moving averages (type/period not shown), downtrend, lower highs, price below moving averages, option buying, risk-reward box
- **Setup:** NIFTY futures 5m making lower highs below both moving averages.
- **Entry:** Long near-ATM put (22100 PE) while the futures trend down; exact trigger not visible.
- **Stop loss:** Red risk area in the drawn position box below entry (~107-108 on the option); exact value not readable.
- **Target:** Green reward area to ~126 drawn; actual exit average 122.46.
- **Filters:** None visible.
- **Testable:** False — Trigger not visible; a proxy would be short futures when the 5m close is below both MAs after a lower high, but this is not shown as a rule.
- **Claimed:** ₹43,080 on the put (3,600 qty, 110.49 to 122.46); screen total ₹74,027.50 with a second position.
- **Source:** [Nifty and banknifty option scalping 🔥 #trading #banknifty #nifty #intradaytrading](https://www.youtube.com/watch?v=KoGl3nzPIGg) [00:24]-[00:52]

### Bearish consolidation below MAs -> buy ATM put with ~1:4.8 RR
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (type/period not shown), trendline on option chart, downtrend, consolidation after large bearish candle, supply zone near moving averages, risk/reward box
- **Setup:** BankNifty spot in a downtrend with price below both moving averages; a large bearish candle followed by a tight sideways range; range top marked as a pink zone near the moving averages and range bottom at the big candle's low.
- **Entry:** Buy ATM put (49800 PE) while spot is still inside the consolidation; the option chart shows a rising trendline under its lows and entry near 99.15. Exact trigger not visible/stated.
- **Stop loss:** Option premium stop about 6.5 points (6.56%) below entry (~92.65), just below the option's rising trendline.
- **Target:** Option premium target about 31.35 points (31.62%) above entry (~130.50), RR shown as 4.82-4.83; position was partly booked as premium rose to ~112-123.
- **Filters:** Trade only with spot below both moving averages (visible), intraday expiry-week option (14 Aug expiry).
- **Testable:** False — Entry trigger and zone definitions are not stated (audio missing). Approximation on spot OHLCV: downtrend (close < EMA fast < EMA slow), large bearish candle (range > 2x ATR), then N-bar inside range; short on break of range low, stop = 6.5% option premium equivalent, target 4.8R. Option premium data needed for exact replication.
- **Claimed:** On-screen P&L: +48,023 then +81,323; open P&L peaked at +1,53,773 on 9,000 qty; a positions table shows +61,073.25 on 9,000 qty (buy 99.17, sell 113.10). Same table also shows a separate 18,000-qty row with -1,58,220.75.
- **Source:** [5star trade #banknifty #nifty #sharemarket #scalping](https://www.youtube.com/watch?v=SQl2NkFVCW4) [00:22]-[00:58]

### Put buy at resistance zone under EMAs in downtrend
- **Style / TF:** scalping · 
- **Indicators / concepts:** EMA (two, lengths not labelled), downtrend, resistance zone, support zone, range
- **Setup:** Spot in a downtrend with EMAs above price, ranging between a pink resistance zone (~12638) and support (~12625); price rejected at the resistance zone.
- **Entry:** Put bought ~101-104 while spot is at the upper zone and the put premium is above its EMAs; scaled from 7,650 to 20,000 qty.
- **Stop loss:** Not shown.
- **Target:** Not shown; exit after a large green put candle (~118-121).
- **Filters:** '09:59' overlay may indicate the time of the trade (not confirmed).
- **Testable:** False — Zones hand-drawn; no trigger, stop or target stated.
- **Claimed:** Trade +2,28,970; day total ₹3,07,826.50 (one row -96,172.50).
- **Source:** [Low risk high reward 🤑🤑](https://www.youtube.com/watch?v=TSJKiefX1p0) [00:01]-[00:36]

## Descending Trendline (5)
### Sell call at descending trendline + resistance zone rejection on expiry
- **Style / TF:** scalping · unknown intraday (short, likely 1m)
- **Indicators / concepts:** two short moving averages (periods not shown), descending trendline, resistance zone, pullback rejection, option selling, expiry day, staggered stop-loss
- **Setup:** Index in an intraday downtrend with a descending trendline over lower highs; a horizontal zone is marked where the trendline intersects the prior breakdown level. Price pulls back up into that confluence.
- **Entry:** When the pullback candle reaches the trendline/zone and is rejected (long upper wick above the line, no close above), sell the near-ATM call (85500 CE, 3,000 qty).
- **Stop loss:** Buy StopLimit orders placed above entry on the option: 1,000 qty at 233.75 (~17 points / ~8% above 216.45) and 1,000 qty at 265.90 (~50 points above), i.e. partial staggered stops.
- **Target:** Pink zone drawn on the option chart near 160 (~56 points below entry); exit/scale-out around 170 suggested by Sell-button clicks, not confirmed.
- **Filters:** Weekly expiry day (27 SEP contract).
- **Testable:** True — Index 1m: trendline through last two lower swing highs; zone = prior breakdown level; short signal when high >= trendline value (within zone) AND close < trendline AND upper wick > body. Stop = above rejection high (or scaled stops), target = prior swing low / ~2-3R. Option stops in premium terms need option data.
- **Claimed:** Open P&L about +1,39,651 on the call; positions screen P&L 2,19,744.25 (2 positions).
- **Source:** [Option selling #trading #stockmarket](https://www.youtube.com/watch?v=8IAXmZKkGJo) [00:01]-[00:58]

### Buy put on retest of broken zone under a descending trendline
- **Style / TF:** scalping · 1m (assumed, timeframe label not legible)
- **Indicators / concepts:** two moving averages on index chart (periods not shown), moving averages on option chart (periods not shown), descending trendline, horizontal resistance zone (broken support), retest, ascending trendline / triangle squeeze, option buying
- **Setup:** Index in a short-term downtrend: descending trendline from a high zone, a horizontal zone (~50,100) that price has already fallen below, and price bouncing back up to the zone/trendline confluence.
- **Entry:** Buy near-ATM put (50100 PE) at market while price is at or just under the zone and trendline. Exact trigger candle not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; exited in parts when the put premium was ~208-215 (from ~182 entry). A support zone at the lows (~50,035) was marked while the trade was open.
- **Filters:** Expiry-day/near-expiry Bank Nifty weekly options (07 AUG contract). Used as a loss-recovery trade with large size.
- **Testable:** True — 1m OHLCV: zone = prior support level; require close < zone, then a bounce whose high reaches zone +/- tol while below a descending trendline through recent swing highs; short (proxy for put buy) on the first bearish close back below the zone; stop above trendline/zone; target prior swing low. Stop/target are assumptions, not from the video.
- **Claimed:** Single trade: row P&L went from -62,249 to +1,94,516; day total from -4,38,867 to -1,82,101.50 (still a net loss).
- **Source:** [How to recover big loss 🤑🤑#banknifty #nifty #scalping](https://www.youtube.com/watch?v=bQspZKdU4LE) [00:06]-[00:57]

### 1-min futures trendline breakdown, buy ATM put
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** trendline, 2 moving averages (settings not shown), horizontal level, descending trendline, breakdown, pyramiding / adding to winner, option buying
- **Setup:** Early session; NIFTY futures 1-min forms lower highs under a falling trendline while sitting on a rising MA line; horizontal level below.
- **Entry:** When futures price breaks down through the trendline/MA confluence, buy NIFTY ATM put (21800 PE) at ~124-125; add second lot when put pushes higher above its moving averages (~126-129).
- **Stop loss:** Not shown explicitly.
- **Target:** Exited near 135.4 on a strong green put candle (about +10 points on the put).
- **Filters:** Morning session (orders ~09:37-09:39 IST).
- **Testable:** False — Needs option premium data and hand-drawn trendline; rough proxy: on NIFTY fut 1m after 09:15, if close < falling trendline and < MA, short futures/buy put; exit +10 points premium. MA lengths not shown.
- **Claimed:** Single trade P&L ₹31,915 (total ₹31,915).
- **Source:** [1 min quick scalping 🔥 #banknifty #nifty #trading #trader #sharemarket #stockmarket](https://www.youtube.com/watch?v=L_M-gx36imE) [00:00]-[00:52]

### Buy put at support zone under descending trendline
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two short moving averages on index chart (periods not shown), moving averages on option chart (periods not shown), descending trendline, horizontal support zone, multiple-touch zone, trendline/zone confluence, option buying
- **Setup:** Morning session; index makes lower highs under a descending trendline down to a horizontal zone (~50,090) touched several times; price has already wicked below the zone and is back at the zone/trendline confluence.
- **Entry:** Buy ATM put (50000 PE) at ~228 while price is at the zone under the trendline. Exact trigger candle not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; quantity reduced from 4,500 to 1,680 when premium was ~247, premium later spiked to ~256.
- **Filters:** Morning session (title). Bank Nifty weekly expiry contract 07 AUG.
- **Testable:** True — 1m OHLCV, first hours: zone = level with >= 3 touches; trendline through two lower swing highs; short (proxy for put buy) when price is within tol of both zone and trendline and a bearish close occurs below the zone; stop above trendline; target prior wick low. Stop/target are assumptions.
- **Claimed:** This trade row closed at -14,435.25; day total shown -41,299.50 ('41,000' overlay).
- **Source:** [Big loss recovery #trading #stockmarket #banknifty #nifty #scalping](https://www.youtube.com/watch?v=mW1Uo6xfhgI) [00:01]-[00:42]

### Buy put on descending-triangle compression at support
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two short moving averages on index chart (periods not shown), three moving averages on option chart (periods not shown), descending trendline, horizontal support zone, descending triangle, stoploss hunting, option buying
- **Setup:** Index in a downtrend makes a bounce to a lower high; a descending trendline from that high and a multi-touch horizontal support zone below converge (lower highs into flat support).
- **Entry:** Buy near-ATM put (79300 PE) at market while price sits at the support zone near the triangle apex. Whether entry waited for a break of support is not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; position held while premium went from ~96 to ~143.
- **Filters:** Expiry-week Sensex options (25 OCT contract). Title suggests the break of support is treated as a stop-loss hunt of longs; not explained on screen.
- **Testable:** True — 1m OCHLV: support = price level touched >= 3 times within tolerance; trendline = line through the swing high and a later lower high; signal short when range between trendline and support < X points and close < support. Proxy put buy with short index; stop above trendline; stop/target must be assumed.
- **Claimed:** Open P&L shown about +2,29,059 on 5,000 qty.
- **Source:** [Stoploss hunting trade 🔥🔥 #trading](https://www.youtube.com/watch?v=oGKBkkHo3FE) [00:00]-[00:57]

## Mean Reversion (4)
### Nifty weekly 200 MA touch long-term buy
- **Style / TF:** long-term · 1w
- **Indicators / concepts:** Moving average 200 (weekly), mean reversion, buy the fear
- **Setup:** Nifty falls to its 200-period moving average on the weekly chart (rare event: ~2011, 2013, 2016, 2020 COVID, now).
- **Entry:** Invest for the long term when the weekly 200 MA is reached; may still dip/consolidate a few weeks.
- **Stop loss:** None stated (long-term investing, no leverage).
- **Target:** None stated; cites past rallies after such touches: ~62% (2016 low-to-high), 80-146% after COVID.
- **Filters:** Long-term investment only; no gambling or leverage.
- **Testable:** True — weekly: ma=SMA(close,200) (speaker also says 'weekly EMA' later); signal when low<=ma*(1+tol) after prior period above; measure forward 52/104-week returns
- **Claimed:** Past touches followed by large rallies (62%, 80-146%); 'no guarantee'.
- **Source:** [Should You Invest in the Stock Market Right Now?](https://www.youtube.com/watch?v=03vmP-pS7AY) [01:05]-[03:06]

### VWAP price magnet (mean reversion toward VWAP)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** VWAP, mean reversion, price magnet, exhaustion, liquidity sweep
- **Setup:** Price trading unusually far (extended) from VWAP.
- **Entry:** Handout: watch for weakening momentum (exhaustion) and wait for confirmation; distance alone is not an entry signal. Speech [00:43-00:51] mentions a liquidity sweep happening before the move, but the exact trigger is garbled.
- **Stop loss:** Not stated.
- **Target:** VWAP itself as the target (speech [00:43-00:51]: 'use it as a target'; caption 'As A Target'). Speech [00:51-00:54] appears to say that if VWAP was nearby, the trade was taken on a 1:2 basis (garbled; likely risk-reward 1:2).
- **Filters:** None stated.
- **Testable:** True — dist = (close - VWAP)/ATR(14). If dist > k (k undefined, parameter), optionally require a sweep of the recent swing high (high > max(high[-n:]) then close back below it), then a bearish confirmation bar (close < open) -> short with target = VWAP; require (entry - VWAP) >= 2*(stop - entry) if applying the 1:2 reading. Mirror for dist < -k. Threshold, sweep and confirmation definitions are not given and must be tuned.
- **Claimed:** None
- **Source:** [Check the related video below for the full VWAP strategy](https://www.youtube.com/watch?v=8UGQcAVWQ3Y&t=43s) [00:43]

### Weekly Bollinger lower-band buy on large-cap stocks
- **Style / TF:** positional · 1w
- **Indicators / concepts:** Bollinger Bands (default settings implied, not shown), mean reversion, oversold, large-cap watchlist
- **Setup:** Universe of ~50 stocks with good market cap. Weekly chart with Bollinger Bands.
- **Entry:** Price comes down to the lower Bollinger Band and forms a candle there ('lower band pe jab price aayega aur candle banayega toh tumko buying karni hai'); example shows a weekly candle touching the lower band then buying.
- **Stop loss:** Example position tool: stop 104.60 points (9.622%) below entry on Reliance weekly; rule not stated in words.
- **Target:** Not stated as a rule; position-tool examples show RR 1, ~2.04-2.09 (~20% gain) and 4.04 (~38.9% gain).
- **Filters:** Large-cap / good market-cap stocks only; weekly timeframe; investing (not intraday).
- **Testable:** True — weekly: mid=SMA(close,20); lower=mid-2*std(close,20); signal when low<=lower (optionally next candle bullish close>open); entry next week open; stop=entry*(1-0.096); targets at 1R/2R/4R; universe = top-50 NSE by market cap.
- **Claimed:** Reliance example: still ~20% in profit today despite Reliance falling; position tools show closed PnL at RR 2.04-4.04.
- **Source:** [Day 83: Bollinger Band investing strategy explained](https://www.youtube.com/watch?v=Sa8q2sY8174) [00:08]-[00:59]

### Mean reversion buy at AOI with rejection + big-body candle
- **Style / TF:** swing · 
- **Indicators / concepts:** mean reversion, buy low sell high, area of interest (AOI), rejection candle, power / big-body candle
- **Setup:** Price falls sharply (series of lower highs drawn) into a horizontal AOI zone where price has previously ranged / reversed (drawn as a band with oscillations).
- **Entry:** At the AOI, wait for a candle with a long lower wick (rejection, small box labelled near the low) and then a big-bodied green candle ('ek body wali candle'); captions say if both combine it is a high-quality buy.
- **Stop loss:** Not shown on screen (audio pending).
- **Target:** Not specified; captions only say 'possibility target' with 80-90% likelihood.
- **Filters:** Do not buy breakouts after an extended rally ('breakout pe buy' marked as the common mistake); at highs sell instead ('Tum sirf sell, sell high').
- **Testable:** True — AOI = support band from prior swing lows/range (e.g. N-bar lowest-low cluster); after a decline (e.g. close < close[20] by X%) price enters band; signal = bar1 lower_wick >= 2*body and low within band, followed by bar2 bullish with body >= k*ATR; buy on bar2 close. SL/target must be chosen by tester (not given).
- **Claimed:** Combining the two special candles at AOI called a '5 star quality trade' with '80 se 90%' chance of hitting target (caption).
- **Source:** [Day 67: Mean Reversion Strategy Explained](https://www.youtube.com/watch?v=xmRyk4y2j2c) [00:35]-[01:07]

## Resistance (4)
### Resistance-turned-support retest (role reversal)
- **Style / TF:** swing · 
- **Indicators / concepts:** resistance, support, breakout, role reversal, retest
- **Setup:** Price is rejected at the same level repeatedly (example Rs 1000), then breaks above it (example 1010/1050).
- **Entry:** When price returns to the old resistance level (1000) after the breakout, that level acts as support where sellers who missed and new investors buy; captions end 'will go up'. Exact entry trigger not shown.
- **Stop loss:** Not shown on screen.
- **Target:** Not shown on screen.
- **Filters:** None visible.
- **Testable:** True — R = level with >=N rejections (high within x% of R, close below R); breakout = close > R; then long when low <= R*(1+tol) and close > R within M bars after breakout. N, x, tol, M, stop and target must be chosen; none given on screen.
- **Claimed:** None
- **Source:** [How does a Resistance become a Support? #shorts](https://www.youtube.com/watch?v=2UkFIQAesN0) [00:01-00:56]

### Nasdaq short at resistance with stop at day high
- **Style / TF:** intraday · 
- **Indicators / concepts:** resistance
- **Setup:** Price trades above a marked resistance after US open.
- **Entry:** Sell when price taps the level and moves back inside.
- **Stop loss:** At the day's high.
- **Target:** Not stated; trade was moved to breakeven/zero and stopped.
- **Filters:** After US market open.
- **Testable:** False — Resistance level visual only.
- **Claimed:** None
- **Source:** [Psychology Behind My $125,000 Gold Trade || Live Trading](https://www.youtube.com/watch?v=6jiD-AwViKA&t=60s) [01:00]

### Power candle breakout of a multi-touch resistance
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** resistance, multiple touches, breakout, power candle, momentum candle
- **Setup:** A horizontal level (prior swing high) that price has touched and been rejected from several times while ranging below it.
- **Entry:** A large-bodied bullish candle ('power candle') breaks and closes above the level; drawing implies going long on/after that candle. Exact trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown; example shows continuation rally after the break.
- **Filters:** Level should have multiple prior touches (5-6 in the drawing); breakout candle must be visibly much larger than the range candles.
- **Testable:** True — On 5m bars: level = highest(high, N) of a range where >=3 bars came within x% of it without closing above; trigger when close > level and body = |close-open| >= k * avg_body(20) with close near high; long at next open; stop/target must be assumed (e.g. below power-candle low, fixed R).
- **Claimed:** None
- **Source:** [How to use Power Candle? #forex #trading](https://www.youtube.com/watch?v=S_KmUlBla_o) [00:08-00:51]

### Gold short from resistance with liquidity/put-support targets, add on FVG inversion
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity heatmap, GEX put support level, resistance, liquidity sweep of current day high, lower high lower low, fair value gap, inverse fair value gap, trailing stop
- **Setup:** Current day high swept 2-3 times; price forming lower highs/lower lows below 4190 resistance; heatmap shows nearest liquidity at 4180 and larger liquidity below (4137).
- **Entry:** Short at 4190 resistance. Add quantity if price breaks (inverts) the bullish FVG on a closing basis; a retest should not go above the level.
- **Stop loss:** Initially wider; reduced to about $500 risk; moved to breakeven before the day's put-support level; tightened after consolidation.
- **Target:** 4175, then day low 4150; on breakdown of put support, next target about $15 (150 pips) lower; then trail the stop (blue trailing line).
- **Filters:** If price holds the put support and sellers get trapped, cut at breakeven. Bullish alternative: if price consolidates above 4200 after US open, target 4220.
- **Testable:** False — Depends on heatmap and GEX data not in OHLCV; partial: short at resistance after repeated sweeps of day high, add on close below bullish FVG low, trail stop.
- **Claimed:** About $32,000 booked in this session; title claims ~$64,000.
- **Source:** [Psychology Behind My $64,000 Trade](https://www.youtube.com/watch?v=URwSTeF5RJM&t=0s) [00:00]

## Morning Star (4)
### Morning star at zone / Fib golden zone buy
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** Fibonacci, morning star, zone, golden zone
- **Setup:** Zone built from wick/body touches, or hourly Fib golden zone level.
- **Entry:** Buy if a morning star forms and its high breaks (one entry taken at the open).
- **Stop loss:** Below the setup; tightened after move (one exited at breakeven, one hit stop).
- **Target:** Not specified.
- **Filters:** None stated.
- **Testable:** True — Morning star at zone low -> buy stop above third candle high; SL below pattern low.
- **Claimed:** Both examples failed (one breakeven, one stop loss); speaker says roughly 5-7 out of 10 hit target, it is a risk-reward game.
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [06:08]-[07:10], [12:15]

### NIFTY morning-star buy at zone in bullish trend
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** morning star, zone, breakeven
- **Setup:** Market bullish; zones marked; price returns to zone.
- **Entry:** Buy after a morning-star-like formation at the zone.
- **Stop loss:** Not stated; moved to breakeven after a rejection (exited at breakeven), market later hit target.
- **Target:** Not specified.
- **Filters:** Speaker intends to give breakeven more space in options as volatility rises.
- **Testable:** True — Detect 3-candle morning star with low inside support zone in uptrend; enter long on close of third candle.
- **Claimed:** None
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s) [12:15]-[13:16]

### NIFTY weekly 200 EMA + morning star + lower Bollinger Band positional long
- **Style / TF:** positional · 1w
- **Indicators / concepts:** EMA 200, Bollinger Bands, morning star, mean reversion
- **Setup:** NIFTY reaches the weekly 200 EMA (last time in 2020) and the lower Bollinger Band; a doji then a morning star forms on weekly.
- **Entry:** Positional long bias after the morning star completes.
- **Stop loss:** Not stated.
- **Target:** Not stated (positional rally).
- **Filters:** None
- **Testable:** True — weekly: low <= EMA200 and low <= lower BB(20,2) and 3-candle morning star pattern -> long at close.
- **Claimed:** Speaker says followers profited in NIFTY options the following week.
- **Source:** [Should You Invest in the Stock Market Right Now? || ₹1 Cr Free Brokerage](https://www.youtube.com/watch?v=kbYrqnsQK2E&t=181s) [03:01]

### Morning Star bullish reversal
- **Style / TF:** swing · 
- **Indicators / concepts:** Morning Star, candlestick pattern, gap down, downtrend, bullish reversal
- **Setup:** Pattern must form after a downtrend (caption).
- **Entry:** Not shown. Pattern as drawn: candle 1 tall red; candle 2 small body (drawn green) with long wicks both sides, body below candle 1 close; candle 3 tall green opening above candle 2 body and closing above candle 1 open.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Downtrend context only; how the downtrend is measured is not shown.
- **Testable:** True — c1 = close[2] < open[2] and abs(close[2]-open[2]) > k*range[2]; c2 = max(open[1], close[1]) < close[2] and abs(close[1]-open[1]) < s*(high[1]-low[1]); c3 = close > open and close > open[2]; downtrend = close[3] < sma(close, n)[3] (k, s, n undefined); signal = c1 and c2 and c3 and downtrend -> bullish
- **Claimed:** None
- **Source:** [Morning Star Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=kQzxPfL_YQU) [00:02]-[00:13]

## Head And Shoulders (4)
### Head and shoulders neckline break (bearish)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** head and shoulders, inverted head and shoulders, neckline, retest, double top / double bottom
- **Setup:** Uptrend; left shoulder high; head makes a higher high and falls back below the left-shoulder level; right shoulder forms when price retests the left-shoulder level from below and fails. Neckline = line through the two troughs. Shoulders need not be equal.
- **Entry:** Drawn sequence: break below the neckline, then a pullback up to the neckline (shown as a hook). Whether he enters on the break or on the neckline retest is not stated on screen.
- **Stop loss:** Not shown.
- **Target:** Not shown (an arrow points down after the neckline break).
- **Filters:** None visible.
- **Testable:** True — Find swing highs LS < H > RS with RS high <= H and roughly near the LS high; troughs T1 (between LS and H) and T2 (between H and RS); neckline = line through T1 and T2; short on close < neckline (optionally on the first pullback to the neckline). Stop and target are not given in the video.
- **Claimed:** None
- **Source:** [Head & Shoulders Chart Pattern in 60 Seconds ⏱️](https://www.youtube.com/watch?v=9DdSVFskc7Y) [00:12]-[01:03]

### Gold head-and-shoulders + 200 EMA confluence breakdown short
- **Style / TF:** intraday · unknown intraday (chart timeframe not legible)
- **Indicators / concepts:** EMA 200, head and shoulders, neckline zone, tight range consolidation, EMA confluence, breakdown
- **Setup:** Price forms a head-and-shoulders top; the neckline support zone coincides with the 200 EMA ('HEAD & SHOULDER + 200 Ema CONFLUENCE'). An earlier chart shows a 'TIGHT RANGE CONSOLIDATION' box.
- **Entry:** Sell when a bearish candle breaks/closes below the neckline + 200 EMA zone ('ENTRY ACTIVATED').
- **Stop loss:** Above the broken zone (red risk box above entry).
- **Target:** Target 1 and Target 2 below; reward box roughly 2-3x risk on chart. Both hit ('TARGET 1 HIT', 'TARGET 2 ACHIEVED').
- **Filters:** Confluence of chart pattern neckline with 200 EMA.
- **Testable:** True — Compute EMA200. Detect support zone where >=2 swing lows cluster within x*ATR and EMA200 lies within that band; require three swing highs with middle highest (H&S). Short on close below zone low; SL = zone high (or right shoulder) + buffer; TP1 = 1R-2R, TP2 = pattern height projection. Pattern detection thresholds are not stated.
- **Claimed:** 'TARGET 2 ACHIEVED' on the single example shown.
- **Source:** [#trading Gold with Market Genius App signals](https://www.youtube.com/watch?v=a_QX2BRDBN0) [01:21]-[02:19]

### Head & Shoulders neckline breakdown short
- **Style / TF:** intraday · 
- **Indicators / concepts:** unlabelled rising blue line (appears to be a moving average), head and shoulders, neckline, breakdown, risk-reward tool
- **Setup:** Prior uptrend; three peaks with the middle (Head) highest and two lower Shoulders; horizontal neckline zone under the lows between the peaks (00:15-00:19).
- **Entry:** Short at the close of the large red candle that breaks and closes below the neckline zone, labelled 'Breakout' (00:21-00:23).
- **Stop loss:** Top of red box, at about the Shoulder 2 high (visual, 00:23-00:25).
- **Target:** Bottom of green box at the rising blue line below; visually about 1.7x the stop distance; marked 'Target hit' (00:32).
- **Filters:** None shown; timeframe not labelled.
- **Testable:** True — Find swing highs S1 < H > S2 with S2 < H and S1 < H after an uptrend; neckline = min/avg of lows between S1-H and H-S2; trigger when a bearish candle closes below neckline; entry = close; stop = S2 high; target = entry - ~1.7*(stop - entry) or the moving-average level below (MA period unknown).
- **Claimed:** Single example shown reaching target.
- **Source:** [Head & Shoulders || Chart Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=cQ53Q7IxcYU) [00:15]-[00:32]

### Head & Shoulders neckline break short
- **Style / TF:** swing · 
- **Indicators / concepts:** head and shoulders, neckline, breakout
- **Setup:** After an uptrend: left shoulder high, higher head, lower right shoulder; neckline drawn through the lows between them.
- **Entry:** Short on the break below the neckline (large red candle through the line).
- **Stop loss:** Red box placed just above the neckline.
- **Target:** Green box below the neckline, extended several times the stop size; exact R:R not labelled.
- **Filters:** None shown.
- **Testable:** True — Find 3 swing highs H1<H2>H3 with H1~H3; neckline = min/line of the two intervening lows; short on close < neckline; stop = neckline + k*ATR; target = entry - n*risk.
- **Claimed:** None
- **Source:** [Master the patterns. Control the risk. Let the profits follow.](https://www.youtube.com/watch?v=PKVViULXzvU) [00:34-00:51]

## Resistance Zone (4)
### Short at retest of broken round-number resistance zone (Nasdaq)
- **Style / TF:** intraday · 
- **Indicators / concepts:** resistance zone, retest, round number, risk-reward, support zone target
- **Setup:** Price traded above ~31,000, broke down sharply below it, made a low near 30,910, then rallied back up into a marked zone 30,987-31,009 (round level 31,000).
- **Entry:** Short as price reaches the zone (captions 'Market. This is an', 'Entering an', 'Karne aa raha hai', 'Ekdam perfect jagah pe', 'Candle dikhti hai toh'). The entry appears to be placed as a level order before the candle reaches the zone; exact trigger candle not stated.
- **Stop loss:** Above the zone (red risk box on position tool); exact price not legible.
- **Target:** Initial RR 1.69; after a strong rejection candle, target extended to about RR 3.7-4.0 toward a lower purple support zone (captions '1:3 ka 1:4 kar dunga', 'Market support pe aa...').
- **Filters:** None stated.
- **Testable:** True — level = round number or prior breakdown level; after close < level - x, wait for high >= level - zone_width; short there; stop = zone_top + buffer; target = nearest prior support or 3-4R.
- **Claimed:** Session P&L shown about +18,000 to +19,600 after two stop losses (account currency not shown).
- **Source:** [Two stop losses, then one trade changed the whole session. 📈](https://www.youtube.com/watch?v=b1hv777le7w&t=14s) [00:14]

### Gold intraday short from resistance to prior-low liquidity
- **Style / TF:** intraday · unknown (intraday, x-axis 19:15-20:30)
- **Indicators / concepts:** horizontal levels, volume profile / order book panel, liquidity heatmap, resistance zone, support, liquidity sweep, prior low as target, scaling in, tight stop
- **Setup:** Price rejected from a red/orange resistance zone near 4,182-4,186 after a downtrend; a blue line marks a prior swing low below (~4,170-4,172) described as support/liquidity.
- **Entry:** Short positions (lots of 3 and 5) placed around 4,181-4,183 per order-panel lines; exact trigger not visible.
- **Stop loss:** Position tool shows stop 0.636 (0.02%) above entry; red zone above the resistance acts as stop area.
- **Target:** Blue prior-low line (~4,170-4,172); multiple TP orders at 4,176-4,180 shown; tool displays Risk/Reward 24.9.
- **Filters:** Captions suggest waiting for the low to be swept ('sweep ho jayega') and noting liquidity is very high below; not specified as a rule.
- **Testable:** False — Discretionary/visual: zone drawing, liquidity heatmap and sweep judgement are not defined. Loose approximation: on intraday bars, short when price rejects a prior swing-high zone, stop just above zone, target = most recent swing low.
- **Claimed:** Live P&L shown climbing to +10,936 (USD per order panel) on this trade; single example.
- **Source:** [Gold Trade Booked Live On YouTube ✅ #trading](https://www.youtube.com/watch?v=KhrJgbBw57Q) [00:17]-[00:57]

### 1m consolidation under resistance, buy put on break of small support zone
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** Fibonacci retracement (0.236/0.382/0.5/0.618/0.786/1.618), moving average lines on option chart (settings not shown), resistance zone, falling trendline, support zone break, Fibonacci retracement, option buying, scaling in
- **Setup:** NIFTY futures 1m: after a sharp fall, price retraces and stalls in a tight range below a resistance zone and under a falling trendline; the retracement sits around the 0.382-0.5 Fibonacci levels of the drop.
- **Entry:** Buy the NIFTY near-ATM PUT (21500 PE) as futures break below the small support zone (~21,461-21,465); position added in 1,800-qty steps.
- **Stop loss:** Not stated.
- **Target:** Not stated; Fibonacci 1.618 extension (21,412.15) is drawn below; exit was taken with futures near 21,435-21,440 and the put around 114.
- **Filters:** Morning session (title 'Live morning scalping').
- **Testable:** False — Zones/trendline are hand-drawn and no stop/target rule is stated. Approximation: after a down leg, if price consolidates N bars with high below 0.382-0.5 retracement and then closes below consolidation low -> short / buy put; exit near 1.618 extension (unconfirmed).
- **Claimed:** Single trade shown: 5,400 qty, buy avg 103.44, sell avg 113.93, P&L +56,645.
- **Source:** [Nifty option scalping 🔥🔥#banknifty #nifty #trading #trader #stockmarket #marketcrash](https://www.youtube.com/watch?v=CJrLzD0baCY) [00:00]-[00:57]

### Sell ATM call on trendline break below resistance zone
- **Style / TF:** intraday · unknown intraday (likely 1m-5m)
- **Indicators / concepts:** two short moving averages (periods not shown), resistance zone, rising trendline break, option selling, hold winners, add to winning position
- **Setup:** BankNifty spot rallies into a drawn resistance zone (about 51,560-51,600) that capped earlier highs; a short rising trendline is drawn under the last up-leg.
- **Entry:** When spot closes below the rising trendline under the resistance zone, sell the near-ATM call (51300 CE shown). Position size was later increased from 3,600 to 4,500 qty while in profit.
- **Stop loss:** Not stated. End-of-video risk-reward tool on the option chart places the stop just above the breakdown candle (10.55 points above 347.20 entry, about 3%); an earlier version of the tool showed 26.75 points.
- **Target:** Not stated. Risk-reward tool target 63.10 points below entry (about 18%), RR 5.98; position was held while premium kept falling (title: hold winning trade).
- **Filters:** A second support zone around spot 51,300 was drawn at 00:42; role unclear without audio.
- **Testable:** True — On spot OHLCV: resistance = cluster of recent swing highs (zone width ~0.1%); trendline = line through last two higher swing lows of the leg into resistance; signal = high within zone in last N bars AND close < trendline value. Simulate short call by short spot/negative delta; stop = high of breakdown swing; exit at 1:5-1:6 RR or next support. Trendline/zone definitions are approximations of hand-drawn lines.
- **Claimed:** On-screen open P&L reached about +2,65,266 on -4,500 qty; RR tool shows 5.98.
- **Source:** [Option selling 🔥 #trading #banknifty](https://www.youtube.com/watch?v=LxIGXws9xk8) [00:01]-[00:58]

## Gap Down (4)
### Gap-down at support, double bottom, buy on new high
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** gap down, support, double bottom, retest
- **Setup:** NIFTY opens gap-down at support, retests and forms a proper double bottom.
- **Entry:** Buy when a new high is made after the double bottom.
- **Stop loss:** Not specified; example stopped out.
- **Target:** Not specified.
- **Filters:** None.
- **Testable:** True — Gap down open into prior support; detect double bottom (two lows within tolerance) in first hour; buy on break of intervening high; SL below lows.
- **Claimed:** Example was a loss.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc&t=548s) [09:08]

### Gap-down day: short the rejection at the gap level (previous session's low zone)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** gap down, gap fill, previous-day level as resistance, rejection candle, partial booking, breakeven stop
- **Setup:** NIFTY opens with a gap down below the previous session's closing candles. A horizontal line is drawn at the bottom of the previous session's final candles. Price rallies from the open all the way back up to that line (gap filled).
- **Entry:** Go short (buy a put; here the 23500 PE) when price touches the line and prints a red (bearish) candle there. Channel flow: 'Sell entry might come in NIFTY' as price reaches the line, then 'Entry activated' about two minutes later.
- **Stop loss:** Above the line / above the high of the touch candle (red zone of the short-position box sits just above the purple line). Exact points not readable.
- **Target:** Two targets below (green zone of the box is roughly twice the height of the red stop zone, i.e. about 1:2, estimated from the picture). At target 1 book partial profits and move the stop-loss to breakeven; exit the rest at the final target.
- **Filters:** Gap-down open day; weekly expiry day in this example (NIFTY marked 'Expires Today'). Entry only after the rally has reached the prior-session level.
- **Testable:** True — On 5m bars: if today_open < prev_day_low_of_last_k_bars (gap down): level = min(low of last k bars of previous session) (k not given; approx. the last few candles). Wait for high >= level. If that bar or the next closes red (close < open) with high >= level: short at close. stop = bar high (+buffer). risk = stop - entry. T1 = entry - 1*risk (exit half, move stop to entry), T2 = entry - 2*risk. Level definition, k and exact target multiples are assumptions read off the chart.
- **Claimed:** Single trade shown: +Rs 3,38,773.50 on 6,630 qty of NIFTY 23500 PE (buy 159.49, sell 210.58). No win rate stated.
- **Source:** [Nifty Gap Down #trading](https://www.youtube.com/watch?v=ootzxXQsLf4) [00:27]-[00:55]

### Gap-down opening long (first trade of the day, failed)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** gap down, opening bounce, long position box, target 1 / target 2
- **Setup:** NIFTY gaps down; the first candle after the open is green followed by small candles.
- **Entry:** Long (NIFTY 23100 Call bought at Rs 197.63) right after the first candles of the session; exact trigger not visible.
- **Stop loss:** Red zone of the long-position box below the entry (roughly below the opening candle's low); exact level not readable.
- **Target:** Green zone above with 'target 1' and 'target 2' labels; target zone is roughly twice the stop zone.
- **Filters:** None shown.
- **Testable:** False — Entry trigger is not visible on screen; only the position box is shown. In the example price nearly reached target 1, fell back to the entry (call sold at Rs 186.15 for a loss), and only afterwards ran through the box top.
- **Claimed:** Loss of Rs 57,430.75 on this trade.
- **Source:** [Nifty Gap Down #trading](https://www.youtube.com/watch?v=ootzxXQsLf4) [00:07]-[00:25]

### NIFTY gap-down green candle, long only on new high (3m)
- **Style / TF:** intraday · 3m
- **Indicators / concepts:** moving average, gap down, bullish bias
- **Setup:** Gap-down open followed by a strong green candle (bullish bias).
- **Entry:** Long only if market makes a new high.
- **Stop loss:** Small stop; moved to breakeven, exited at breakeven (-20 points).
- **Target:** Small target; no 50% partial booking because targets are already small.
- **Filters:** None
- **Testable:** True — gap down open; first 3m candle bullish; long on break of its high; SL small; move to BE after favourable move.
- **Claimed:** Breakeven/small loss.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=608s) [10:08]

## Horizontal Support/Resistance (4)
### Gold long on break above horizontal level (shown trade example)
- **Style / TF:** intraday · 
- **Indicators / concepts:** horizontal support/resistance, breakout, long position tool
- **Setup:** Not stated. Chart shows price ranging, then breaking up through a horizontal blue level/zone.
- **Entry:** Not stated. Long-position box starts just above the blue level after the break.
- **Stop loss:** Not stated. Red stop area drawn tightly just below the entry/blue level.
- **Target:** Not stated. Green target area is several times taller than the stop (high RR visually); price reached the top of the box before reversing.
- **Filters:** None shown.
- **Testable:** False — Visual-only trade example; level selection, entry trigger, stop and target rules are not stated on screen, so it cannot be coded faithfully.
- **Claimed:** Phone message in 'Super Trades' channel: 'Gold Final Target Smashed ... Book Profits Everyone' (single trade, around 4410.84).
- **Source:** [The Traders Battle Dubai is going amazing! 🔥 #trading](https://www.youtube.com/watch?v=nwa8zHhR7IY) [00:24]-[00:46]

### Next-day watchlist: break of multi-touch horizontal level on 15m with 200 EMA side
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** EMA 200 (close), horizontal support/resistance, multiple touches, trendline break, consolidation box above support, measured move
- **Setup:** Stock or index trades against a horizontal level touched several times over the last 2-3 sessions. Shorts shown below the 200 EMA (Cipla ~1,065 support with EMA 200 at 1,083.86; Apollo Hospitals ~4,427 support with EMA 200 at 4,531.69 and a red box over the narrow 4 Jan range). Long shown above the 200 EMA (TCS ~3,320 resistance with EMA 200 at 3,278.09). Nifty has already broken its rising trendline from the 26 Dec low.
- **Entry:** Not stated on screen. Implied by the drawings: trade the break of the marked horizontal level (below support for shorts, above resistance for longs).
- **Stop loss:** Not shown.
- **Target:** Next dashed horizontal level (Apollo 4,381.25 below; TCS 3,333 and 3,351.95 above; Nifty 17,938.35 then 17,807.50 below). On TCS a price-range tool measures about 13.85 points (0.42%) above the level.
- **Filters:** Futures buildup screener shown as context: Nifty flagged 'Short Buildup' (price down, OI up).
- **Testable:** True — On 15m bars: level = price touched >= n times within the last m sessions (n, m, tolerance undefined in video); ema200 = EMA(close, 200); short = close < level_support and close < ema200; long = close > level_resistance and close > ema200; target = next prior swing level. OI buildup filter needs futures OI data, not OHLCV.
- **Claimed:** None
- **Source:** [Nifty Flag & Pole Breakout || Market Analysis for Tomorrow || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=p3-6osc15sk) [01:41]-[06:43]

### NIFTY short from supply zone with two targets (shown, not explained)
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** horizontal support/resistance, supply zone, partial exit at target 1, trail remaining quantity with a price-based exit
- **Setup:** On the NIFTY 1-hour chart a horizontal line near the prior low is drawn and price is falling back to it after a rally. On the 5-minute chart a purple zone is drawn above price at the top of a large red candle.
- **Entry:** Short (bought NIFTY 24150 Put) near the top of the red candle under the purple zone; exact trigger not shown.
- **Stop loss:** Red risk box above entry, up to the purple zone; channel message later says exit remaining quantities if market goes above 24128.45 (a stop moved down after Target 1).
- **Target:** Two labelled targets (TARGET 1, TARGET 2) below entry; 'Final Target Hit' message shown. Reward area visibly larger than risk area (roughly 2:1, read from box sizes).
- **Filters:** None visible.
- **Testable:** False — Zone drawing and entry trigger are discretionary and not explained on screen; without audio the rules cannot be coded.
- **Claimed:** Broker screen: NIFTY 24150 Put, qty 12610, bought avg 126.96, sold avg 140.70, profit +Rs 1,73,293.25.
- **Source:** [Use Social Media to upgrade your life with skills & 💰 #trading #forex #trader #stockmarket #gold](https://www.youtube.com/watch?v=ufdouMCCaGE) [00:49]-[01:36]

### Return to old breakout-base / swing level reaction (visual only)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** horizontal support/resistance, breakout base, retest, wick rejection
- **Setup:** Mark a horizontal level at a prior swing/consolidation level or at the price where a strong impulsive breakout started; wait for price to come back to it later.
- **Entry:** Not stated. Visual: lines are touched by long-wicked candles and price moves away from them.
- **Stop loss:** Not stated.
- **Target:** Not stated; one example measured +5.10% (179.09 pts, 15 bars) from the ~3,509 line.
- **Filters:** None shown.
- **Testable:** True — Identify impulsive breakout bar (e.g. large range bar leaving a consolidation); level = its open/base price. Later, when low <= level and close > level, flag a reaction; measure forward return. Thresholds are not given in the video.
- **Claimed:** One example shown: +5.10% bounce in 15 daily bars from the 3,509 level (02:58-03:10).
- **Source:** [How Price Action Actually Works | Deep Explanation #trading ](https://www.youtube.com/watch?v=gYD-3OP6GMw) [00:00-03:10]

## Supply/Resistance Zone (4)
### NIFTY swing short on red candle breaking below marked zone
- **Style / TF:** swing · 15m, 1h
- **Indicators / concepts:** supply/resistance zone, breakdown confirmation, candle close below zone
- **Setup:** Price trades up into a pre-marked horizontal supply/resistance zone (purple line on NIFTY DEC FUT / spot chart).
- **Entry:** Sell/short entry when a strong red candle closes below the marked zone. Channel's stated NIFTY swing levels: Entry 26069.
- **Stop loss:** SL 26205.75 (above the marked zone).
- **Target:** Target 1 25927, Target 2 25824, Target 3 25709. Book 1/3 at Target 1 and shift SL to breakeven to make the trade risk-free.
- **Filters:** Minimum capital stated: without hedge 2.5L+, with hedge 1.5L+. Keep NIFTY DEC FUT on watchlist. Described as high reward-low winrate.
- **Testable:** True — Define resistance zone from prior swing highs; short when a candle closes below zone low after tagging the zone; SL above zone; TP1/TP2/TP3 at fixed point distances; move SL to BE after TP1. Exact zone definition is visual/discretionary, so results approximate.
- **Claimed:** Screenshots claim NIFTY Target 1 Hit (140+ points running), then 'Heading towards Target 2', then 'Final Target Hit'; SBIN Target 1 Hit. Broker screens show +11,54,940 and +75,723.75 total P&L.
- **Source:** [Stock Market #trading learnings](https://www.youtube.com/watch?v=ryXnt77BQyM&t=56s) [00:56]

### SBIN swing short on red candle below zone
- **Style / TF:** swing · 15m, 1h
- **Indicators / concepts:** supply/resistance zone, breakdown confirmation
- **Setup:** SBIN trades up into a marked zone.
- **Entry:** Short entry if a good red candle forms/closes below the marked zone.
- **Stop loss:** Not shown numerically; implied above the zone.
- **Target:** Book partial profits at Target 1 and shift SL to breakeven; exact SBIN target levels not shown.
- **Filters:** Same channel risk-management note as the NIFTY call.
- **Testable:** False — Levels not fully specified on screen; zone is discretionary.
- **Claimed:** Screenshot claims SBIN Swing Target 1 Hit.
- **Source:** [Stock Market #trading learnings](https://www.youtube.com/watch?v=ryXnt77BQyM&t=54s) [00:54]

### NIFTY short on red candle below marked zone after opening spike
- **Style / TF:** intraday · 
- **Indicators / concepts:** supply/resistance zone, opening spike rejection, red candle confirmation below zone, two targets, partial profit and stop to breakeven
- **Setup:** A horizontal zone is pre-marked above the previous session's price (blue line on the laptop chart, purple band on the Telegram charts). At the open (Mon 01 Dec '25) NIFTY spikes up into/through the zone and falls back.
- **Entry:** Telegram text: 'NIFTY - Sell Entry might come if we get a good red candle below the zone.' followed by 'NIFTY - Entry activated'. On the chart the short-position tool starts at about 09:25 just below the blue line after the rejection candles.
- **Stop loss:** Red box above the entry extending above the blue zone line to roughly the opening spike high; price not readable.
- **Target:** Two targets marked on the Telegram chart. Messages: 'TARGET 1 HIT - Book some partial profits and shift your SL to breakeven to make this trade risk free now', then 'Heading towards TARGET 2', then 'Final Target Hit - Book your profits'. On the laptop chart the green target box is visibly larger than the red stop box (roughly 1.4:1) and is reached around 11:55.
- **Filters:** Entry only if a 'good' red candle forms below the zone (size not defined). Trade taken in the first 15 minutes after the open.
- **Testable:** False — Zone construction is not shown, so not codable as-is. Proxy: zone = prior-day high band (or first-candle high); if price trades into zone after open and a bearish candle with body > k*ATR closes below zone low -> short at close; sl = session high; tp1 = 1R (close half, sl to entry); tp2 = ~1.4-2R.
- **Claimed:** Broker screen for the day: NIFTY 2nd DEC 26400 PE +1,03,203.75, NIFTY 9th DEC 24600 PE +11.25, NIFTY DEC FUT -23,385.00, Total P&L +79,830.00 (single day, no win-rate claim).
- **Source:** [Trading Skill Set!! #trading](https://www.youtube.com/watch?v=wFRofNAwXAo) [01:07]-[01:40]

### Rejection at resistance zone + trendline, buy put on 1m support break
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** two moving averages (settings not shown), supply/resistance zone, rising trendline, support break, option buying
- **Setup:** 5m NIFTY futures: price rallies into an upper pink resistance zone that coincides with a rising trendline; red candles appear at the zone.
- **Entry:** 1m NIFTY futures: price drops below a small shaded support zone (~21,650-21,655) and below the moving averages; buy the NIFTY 21700 PUT (near ATM).
- **Stop loss:** Not stated; a horizontal line on the put chart near 176.60 sits under the entry line at ~182.90 (likely stop, not confirmed).
- **Target:** Not stated; exits were roughly 8-9 option points per trade (199.09 vs 190.76; 192.04 vs 182.88).
- **Filters:** Morning session (title 'Morning quick scalp').
- **Testable:** False — Zones and trendline are hand-drawn; no rule for drawing them or for exit is given. Approximation: on 5m, high touches prior swing-high zone and closes red; then on 1m, close < recent consolidation low and close < both MAs -> short NIFTY / long put proxy; exit at fixed points (undefined).
- **Claimed:** Two winning put trades shown: +29,985 and +33,000, total +62,985 (3,600 qty).
- **Source:** [Morning quick scalp 🔥🔥#banknifty #nifty #intradaytrading #sharemarket #stockmarket](https://www.youtube.com/watch?v=cBJ9iXA8h7M) [00:00]-[00:28]

## Liquidity Levels (4)
### Post-fall pause levels with sweep-and-retest (visual only)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity levels, horizontal levels after sharp fall, sweep of prior low, break and retest
- **Setup:** After a sharp fall, mark horizontal levels where price pauses / forms small lower highs after the fall (board: 'Sharp fall level X, After fall ruke'). The sharp-fall start level itself appears to be marked X (rejected).
- **Entry:** Not stated on screen. Chart sketch shows price dipping slightly below a marked low line (circled), then rising, breaking a middle horizontal level and retesting it before continuing up.
- **Stop loss:** Not shown.
- **Target:** Drawn arrow points to the next higher marked horizontal level (top line) after the retest; no RR given.
- **Filters:** Example is XAUUSD 1-minute chart, evening session (approx 20:00-22:00 chart time) on 03 Mar '26.
- **Testable:** False — Level definition is only partly visible (pause after sharp fall) and entry/stop are not stated; could later be approximated as: detect impulse drop (e.g. N-bar % decline), take subsequent swing highs as levels, trigger on sweep below prior swing low + close back above, target next level. Needs audio to confirm.
- **Claimed:** None
- **Source:** [How To Find Liquidity Levels](https://www.youtube.com/watch?v=BByidbsPEEI) [00:04]-[01:36]

### Impulse-origin levels as pullback targets ('pov destiny')
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity levels, impulse origin, higher low, destiny level, no S/R or Fibonacci
- **Setup:** Price makes an impulsive up-move and tops out. Mark (1) the top of the impulse, (2) the higher low from which the last impulse leg started, (3) the low before the whole rally ('pov destiny'). Audio: drop support/resistance and Fibonacci; use only these levels.
- **Entry:** Not stated or shown.
- **Stop loss:** Not stated or shown.
- **Target:** Visually, after the top, price returns to the last higher-low line and then toward the 'pov destiny' line.
- **Filters:** None stated.
- **Testable:** False — Entry and stop not given. Could be studied as: after a swing high, measure how often price retraces to the origin of the last impulse leg and to the rally's starting low.
- **Claimed:** None
- **Source:** [Simple Way To Mark Liquidity Levels 🎯](https://www.youtube.com/watch?v=gERFBOAiTh4&t=31s) [00:31]

### Post-fall pause high as liquidity target, pullback to mid level (visual only)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity levels, post-fall pause high, V-recovery to prior level, pullback to breakout level
- **Setup:** After a sharp fall, mark the high of the first pause after the fall began (upper line) and the low of the fall (lower line). After price recovers, mark the level where the recovery paused (middle line).
- **Entry:** Not stated. A long-position box is shown with its entry near the lower part of the move; later sketch shows a bounce from the middle line.
- **Stop loss:** Not readable beyond the position box ratio; stop distance implied by RR 2.35 but not stated.
- **Target:** Upper line (the post-fall pause high); position tool shows target 14.05 points (0.342%), risk/reward ratio about 2.35. Later sketch target is above the upper line after the mid-level pullback.
- **Filters:** XAUUSD 1-minute, approx 21:45-22:45 chart time on 02 Jul '26.
- **Testable:** False — Could later be approximated: detect sharp N-bar drop; level = first swing high after drop start; long on reclaim of drop low area with TP at that level and RR >= 2. Entry/stop not visible, so not coded yet.
- **Claimed:** None
- **Source:** [How To Find Liquidity Levels 🤫](https://www.youtube.com/watch?v=iQVScfMkweU) [00:00]-[00:57]

### Mark impulse origin levels as price destinations
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** liquidity levels, impulse origin, higher low, swing low, stop-loss cluster
- **Setup:** A sharp impulse rally. Mark: (1) top of the impulse/breakout candle, (2) the low right before the impulse candle, (3) the swing low where the move started, labelled 'pov destiny'.
- **Entry:** Not stated.
- **Stop loss:** Not stated; sketch labels 'SL' near the top of the final swing.
- **Target:** Visually, after the top forms price falls back to the marked lows; the lowest line is labelled 'pov destiny'.
- **Filters:** None visible.
- **Testable:** False — Untestable as stated. Levels are mechanical (impulse candle high, pre-impulse low, swing low) and could be coded, but the trade direction, trigger and stop are not shown.
- **Claimed:** None
- **Source:** [Simple Way To Mark Liquidity Levels](https://www.youtube.com/watch?v=nogTzeMdveg&t=27s) [00:27]

## Trend Continuation (4)
### Pullback to impulse breakout level (trend continuation)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** trend continuation, breakout retest, impulse base
- **Setup:** Uptrend; a strong impulse leg breaks above the prior range. Mark the price where the impulse started/broke out.
- **Entry:** Long when price pulls back to that marked level (examples: BTC line 20:15 -> pullback 20:40; ETH line 20:13 -> 20:45; BTC line 20:44 -> 21:00).
- **Stop loss:** ETH example: 3.13 (0.142%) below entry, just under the level.
- **Target:** Not stated; ETH box has a large target (RR 9.3 shown as open P&L). 'ctc' label appears on the box.
- **Filters:** Only in an uptrend (each example is a higher leg).
- **Testable:** True — Detect impulse: N consecutive strong green bars; level = high of range before impulse (or open of first impulse bar). After a new high, if low <= level*(1+tol) and close > level -> long; stop = level - 0.15%; exit by trailing or fixed RR (not stated).
- **Claimed:** ETH box: Open P&L 22.78, Risk/reward 9.3 (single example).
- **Source:** [Never Miss A Trend Again 🤫](https://www.youtube.com/watch?v=OZ9tNil-5i0&t=21s) [00:21]

### 1m trend pullback/consolidation scalp in ATM call with fixed 1:3 RR
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (lengths not shown), trend continuation, pullback to moving average, consolidation breakout, fixed risk-reward
- **Setup:** Nifty futures 1m in a strong uptrend; price above both moving averages after an impulsive leg; option forms a small sideways base near the faster MA.
- **Entry:** Buy call at market during the consolidation (~98 on 20700 CE), add on hold above the faster MA.
- **Stop loss:** Sell-stop ~2 points below entry (96), below the consolidation lows (2.04%).
- **Target:** 6 points above entry (~104), RR 1:3; exited ~103.94.
- **Filters:** Afternoon (~14:36-14:45 IST) trade in direction of the 1m trend; price above both MAs.
- **Testable:** True — 1m: fast_ma > slow_ma and close > fast_ma; after a strong up bar sequence, wait for k-bar range (e.g. 4-6 bars) holding above slow_ma; buy at close; stop = entry - 2% (or range low); target = entry + 3*risk. Underlying futures can proxy the option; MA lengths and range size are assumptions.
- **Claimed:** Closed P&L about ₹11,830 on 2000 qty (unverified).
- **Source:** [Live scalping #trading #banknifty #nifty #intradaytrading](https://www.youtube.com/watch?v=4xRcOumu0J4) [00:09]-[00:52]

### BTC short on failed pullback to moving averages in a fall (visual only)
- **Style / TF:** scalping · 5m, lower timeframe (unreadable, likely 1m)
- **Indicators / concepts:** two short moving averages (periods not shown), trend continuation, pullback to moving average, risk-reward box, trailing stop
- **Setup:** Visible on chart: BTC trending down with candles below two falling moving averages after leaving a sideways range.
- **Entry:** Not stated. Visually, short entered after a bounce rallies into the moving averages and the next red candles turn back down below them.
- **Stop loss:** Not stated. The stop-loss line is drawn just above the bounce high (label amount about -1,102.68); later the stop line is moved down closer to entry (label about -242.68).
- **Target:** Not stated. Take-profit line drawn below entry (label amount about +2,009.12), roughly 1.8x the initial risk.
- **Filters:** Title mentions an 'event'; which event is not shown.
- **Testable:** True — Downtrend: close < MA_fast < MA_slow on 5m. On lower TF: price rallies to touch MA, then bearish bar closes back below MA -> short; stop = swing high of the rally; target = entry - 1.8*risk; move stop toward entry once price moves in favour. MA periods and trail rule not given.
- **Claimed:** None
- **Source:** [Scalping in Bitcoin 🔥🔥](https://www.youtube.com/watch?v=d1ZyL70nOuM) [00:18]-[00:58]

### Buy ATM call on flag/triangle consolidation in strong uptrend
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (periods not shown), trend continuation, bull flag / pennant, rising trendline, averaging into pullback, partial profit booking, option buying
- **Setup:** Strong trending day: BankNifty making higher highs above both MAs; a small pullback forms near the high, bounded by a short descending line above and a rising trendline below.
- **Entry:** Buy near-ATM call (53900 CE, 4,500 qty) while price holds the rising trendline/MAs inside the consolidation. Quantity doubled to 9,000 when premium dipped and then turned back above the fast MA.
- **Stop loss:** Not shown. Drawdown reached about -70,082 before averaging.
- **Target:** Not shown; half (4,500) sold into the spike to ~370-382 premium.
- **Filters:** Strong trend day; expiry-week contract (25 SEP).
- **Testable:** True — 1m index: trend filter close > EMA_fast > EMA_slow and N-bar higher highs; consolidation = last k bars range < x * ATR within y% of day high; enter long on close above consolidation's descending line (or above fast MA after touching it). Scale out 50% at +R; stop below rising trendline (assumed).
- **Claimed:** Day P&L -1,13,692.25 before the trade; trade open P&L about +1,69,684 at the partial exit (title says big loss recovered).
- **Source:** [Quick scalping 🔥🔥 #trading #stockmarket](https://www.youtube.com/watch?v=FZr1gMNyv9M) [00:01]-[00:58]

## Retest (3)
### Order-block retest short in stock index (Dow Jones)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** retest, order block, break of low
- **Setup:** Bearish market falls, then retests up into an order block.
- **Entry:** Sell at the order block retest / when a new low breaks.
- **Stop loss:** Not specified.
- **Target:** Booked after breakdown following a short sideways phase.
- **Filters:** Speaker: stock indices (India/US) respect retests well; gold respects retests less, and breakouts, traps, sniper entries and order blocks work better in gold.
- **Testable:** True — After bearish BOS, wait for return into bearish OB; short on close below prior minor low; SL above OB.
- **Claimed:** None
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [11:14]-[12:15]

### Retest + lower high + breakdown short (gold, last trade)
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** retest, lower high, breakdown
- **Setup:** After a big fall, price returns to retest the same point and forms a lower high.
- **Entry:** Short on breakdown after the lower high.
- **Stop loss:** Very small stop (stated ~28,000 INR risk, framed as 'can I afford to give this').
- **Target:** 1:2 to 1:3 / 1:2.5, trailing.
- **Filters:** Taken as a risky last trade funded from day's profits; if stopped (third SL) he shuts down for the day.
- **Testable:** True — After large down impulse: detect pullback to breakdown level forming lower high; enter short on close below pullback low; SL above lower high; TP 2-3R.
- **Claimed:** None
- **Source:** [Psychology Behind My $1,40,000+ Gold & Bitcoin Trade](https://www.youtube.com/watch?v=9oGcdVP7kAI) [23:27]-[24:29]

### Retest of previously marked level
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** retest, lower high, negative price action
- **Setup:** Missed a move. Keep the original bias (e.g. sell in LH/LL structure); wait for price to return to the pre-marked turning-point level (or to a broken level).
- **Entry:** At the level, enter in original direction on negative price action (HPR/red candle) for sells, or buy on retest of a broken level.
- **Stop loss:** Not specified.
- **Target:** Not specified.
- **Filters:** Do not flip bias just because price rallied into the level.
- **Testable:** True — After break of zone, wait for price to revisit zone; enter on rejection candle in breakout direction.
- **Claimed:** None
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [49:55]-[50:56]

## Higher-Timeframe Downtrend (3)
### Gold 5-min trap short at 200 EMA confluence in HTF downtrend
- **Style / TF:** intraday · 5m, higher-timeframe-trend
- **Indicators / concepts:** EMA 200, higher-timeframe downtrend, liquidity trap at recent levels, EMA confluence, bearish confirmation candle
- **Setup:** Gold (XAUUSD) trading in a downtrend on the higher timeframe; price forms a 'trap' at recent levels that coincides (confluence) with the 200 EMA on the 5-minute chart.
- **Entry:** Enter short after a strong bearish candle confirmation at the trap/200-EMA zone.
- **Stop loss:** Not specified numerically in the shown post (channel only says 'follow risk management').
- **Target:** Downside continuation; claimed target smashed in a single candle, 380++ pips from entry.
- **Filters:** Only take the short when the higher-timeframe trend is down and the setup aligns with the 200 EMA on 5m.
- **Testable:** True — On 5m Gold: require HTF (e.g. 1h/4h) trend down (price below long EMA / lower highs). Flag a short when price rallies back into the 200-EMA(5m) zone near a recent swing high ('trap'), then a bearish engulfing/strong-bear candle closes; enter short at that candle close. 'Trap' and 'strong bearish confirmation' are discretionary and need concrete definitions to backtest; stop size not given.
- **Claimed:** 'Target Smashed in a Single candle', '380++ pips down right after our entry'; January report: Targets Hit 9, Stop Losses 10.
- **Source:** [#trading on Monday GOLD !!](https://www.youtube.com/watch?v=73OEEqbmj9Y) [00:25-00:31]

### HTF downtrend + support-zone breakdown short
- **Style / TF:** intraday · unknown HTF, unknown intraday (likely 5m-15m)
- **Indicators / concepts:** higher-timeframe downtrend, support zone, breakdown, trend continuation, multiple targets
- **Setup:** Higher timeframe chart in a downtrend (lower highs/lower lows, label 'Downtrend on the TF'); on the lower timeframe price returns to a marked 'Important Support Area' (horizontal blue zone built from a prior swing low).
- **Entry:** Short when a strong bearish candle closes below the support zone ('Entry Activated' arrow points at the breakdown candle just below the zone).
- **Stop loss:** Above the zone / recent lower-timeframe swing high (top of the pink risk box sits above the blue zone); exact level not legible.
- **Target:** Target 1 at a horizontal level below entry (marked 'Target 1'); final target at the bottom of the green reward box. Box drawing suggests reward roughly 2x+ risk, ratio not stated.
- **Filters:** Trade only in direction of the higher-timeframe downtrend.
- **Testable:** True — Approximation: htf_trend_down = htf_close < htf_EMA and htf lower highs; support = min(low) of a prior swing cluster over N bars; short when close < support - buffer with body > k*ATR; SL = max(high) of last M bars above support; TP1 = entry - 1R, TP2 = entry - 2R.
- **Claimed:** On-screen: 'Target 1 Hit' and 'Final Target Smashed' for this single trade; Telegram post 'Book Profits Everyone'.
- **Source:** [#trading #gold with community free of cost](https://www.youtube.com/watch?v=yuU6yD5h0dQ) [00:11]-[01:23]

### Downtrend continuation short below important support (as shown)
- **Style / TF:** intraday · unknown (higher TF for trend, lower TF for entry)
- **Indicators / concepts:** higher-timeframe downtrend, support area, position tool with Target 1 and final target
- **Setup:** Higher-timeframe chart labelled as a downtrend; price pulling back/ranging above a box labelled 'Important Support Area'.
- **Entry:** Short position box labelled 'Entry Activated' placed at a blue horizontal zone after a bearish move; exact trigger not stated on screen.
- **Stop loss:** Red risk box above entry (exact level not readable).
- **Target:** Two targets: 'Target 1 Hit' level partway down, then 'Final Target Smashed' at bottom of reward box; second-target holding mentioned in Telegram post.
- **Filters:** Trade with the higher-timeframe downtrend.
- **Testable:** False — Visual-only; zone placement, trend label timeframe and entry trigger are not specified. Would need audio to define rules.
- **Claimed:** Telegram post: 'Nasdaq Final Target Smashed, Book Profits Everyone!'; a screenshot shows a profit figure of about 6,063.20 on a closed trade (2026-10-16).
- **Source:** [#trading #gold with community free of cost](https://www.youtube.com/watch?v=Z31Q56-6ZLw) [00:11]-[01:10]

## Trap Trading (3)
### Bull trap short (failed breakout above prior high)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** trap trading, failed breakout, bull trap, resistance, smart money
- **Setup:** Price makes a swing high (blue horizontal line), pulls back, then rallies and breaks above that high.
- **Entry:** Short when price falls back below the broken high/blue line after the breakout ('Right time to short' at the re-cross). Second drawn line at the pullback low appears as next level.
- **Stop loss:** Above the trap (breakout) high; example label 'Stop: 0.85 (0.47%)'.
- **Target:** Fixed RR; example target 2.13 (1.17%), risk/reward 2.51 (intro caption '1:2.5'); an earlier version showed 1.88 (1.02%), R:R 2.21.
- **Filters:** None stated on screen.
- **Testable:** True — H = most recent confirmed swing high (pivot, k bars each side). If high > H (breakout) and within m bars close < H -> short at close. stop = max(high since breakout). target = entry - 2.5*(stop-entry). k, m not stated; choose e.g. k=3, m=6 on 5m bars.
- **Claimed:** Single example trade with R:R about 2.5.
- **Source:** [Most traders enter where smart money exits! || Trap Trading](https://www.youtube.com/watch?v=7Tz6XWlaQgY) [00:12]-[00:29], example [00:43]-[01:04]

### Bear trap long (failed breakdown below support)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** trap trading, failed breakdown, bear trap, support
- **Setup:** Price falls, bounces, then breaks below a horizontal support line drawn at the earlier low.
- **Entry:** Long when price comes back above the broken support (circle drawn at the reclaim point).
- **Stop loss:** Not shown; by mirror logic below the trap low (not stated).
- **Target:** Not shown; drawing shows continuation higher.
- **Filters:** None stated.
- **Testable:** True — L = most recent swing low. If low < L and within m bars close > L -> long. stop = min(low since breakdown); target = 2.5R (mirror of short example; not stated for long).
- **Claimed:** None
- **Source:** [Most traders enter where smart money exits! || Trap Trading](https://www.youtube.com/watch?v=7Tz6XWlaQgY) [00:30]-[00:40]

### Failed breakout (trap) reversal at a zone, entered on the first close back inside
- **Style / TF:** intraday · 
- **Indicators / concepts:** trap trading, fake breakout, liquidity sweep, support/resistance zone
- **Setup:** A horizontal support/resistance zone (purple box). Price breaks through the zone (above resistance or below support), drawing breakout traders in.
- **Entry:** After the break, price closes back inside the zone in the opposite direction ('break karke andar ki closing'); take the trade on that first close back inside without waiting for a second one ('pehle wale mein hi sell maarna hai, doosre ka wait nahi karna'). Short after a failed upside break, long after a failed downside break.
- **Stop loss:** Beyond the extreme of the false break (short example: stop just above the spike high; tool shows stop 4.00 points, 0.016%).
- **Target:** Fixed risk/reward on the position tool: target 9.10 points (0.037%), risk/reward ratio 2.27.
- **Filters:** Trade only one style (breakout or trap), chosen by backtesting; a trap trader does not look at breakouts and waits only for traps.
- **Testable:** True — zone_hi/zone_lo from prior swing levels (e.g. rolling N-bar high/low); bull trap: high>zone_hi then first bar with close<zone_hi -> short at that close, stop=max(high since break)+buffer, target=entry-2.27*risk; bear trap mirror (low<zone_lo then first close>zone_lo -> long). Zone definition, N, buffer and timeframe not specified.
- **Claimed:** None
- **Source:** [Day 87: Fake Breakout And Trap Trading Explained](https://www.youtube.com/watch?v=C_73IFsYZFg) [00:09]-[01:11]

## Order Flow (3)
### Negative-delta hammer = absorption (bullish)
- **Style / TF:** intraday · 
- **Indicators / concepts:** Volume footprint (ATR 14, Buy and sell), Delta, order flow, footprint chart, delta, absorption, hammer candle
- **Setup:** Price in a decline/base on a footprint chart (OANDA gold shown).
- **Entry:** Not stated on screen. Drawing shows a hammer candle with negative delta (D = -ve), circled and marked as absorption, followed by an upward move.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Requires bid/ask (footprint) volume data; on-screen captions rate Bookmap/ATAS data as '100% accurate' and TradingView Premium as '95% accurate'.
- **Testable:** False — Not codable from OHLCV alone: needs per-bar buy/sell (delta) volume. With delta data: hammer = lower_wick >= 2*body and close near high; signal = hammer and delta < 0 (absorption) -> bullish.
- **Claimed:** None
- **Source:** [Check the related video below for the full video 👇](https://www.youtube.com/watch?v=AL3pp7kfTBA) [00:44]-[00:59]

### Footprint delta: read aggressor side
- **Style / TF:** intraday · 
- **Indicators / concepts:** Volume footprint (ATR 14, Buy and sell), Delta, order flow, delta, buy vs sell volume, aggressive sellers/buyers
- **Setup:** Chart type set to Volume footprint so each candle shows buy and sell volume per price box.
- **Entry:** Not shown. Only interpretation: negative delta (sell volume > buy volume) means sellers are aggressive; positive delta means buyers are.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** False — Needs bid/ask (buy/sell aggressor) volume per bar, not available in plain OHLCV. If tick data with aggressor side exists: delta = buy_vol - sell_vol; sellers_aggressive = delta < 0.
- **Claimed:** None
- **Source:** [Understanding Delta In Order Flow 📊 #trading](https://www.youtube.com/watch?v=EiMsswQ1G8Y) [00:17]-[00:51]

### Delta divergence absorption reversal (short at top)
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** volume delta (footprint), volume, order flow, delta divergence, absorption, trapped buyers, effort vs result
- **Setup:** At a top / area of interest (order block, supply zone, VAH, POC), a candle forms with an upper wick and negative price action (red body or wick-dominant) while its delta is positive — buyers made the effort but sellers won (buyers trapped/absorbed).
- **Entry:** Short when the next candle breaks the low of the divergence candle with a red body AND negative delta (red body + red delta). On 5m, an equivalent is: green body/green delta candle followed by a red candle breaking its low with red delta (together forming a 10m wick candle), ideally followed by another sell candle.
- **Stop loss:** Above the divergence (trap) candle high, with some safety buffer depending on pips (example: if candidate distances were $2/$3/$5, use $5).
- **Target:** Hold with confidence for 1:2, 1:3 or 1:4 depending on the next target level.
- **Filters:** Rare setup (not hourly). Combine with order block / supply-demand / value area / POC locations; trading absorption anywhere still loses. 15m preferred (better wicks); 5m works with extra interpretation. Speaker would double risk-per-trade on this '5-star' setup.
- **Testable:** False — Requires per-candle buy/sell (aggressor) volume, not OHLCV. With delta data: div = (close<open or upper_wick>body) and delta>0 at swing high; trigger next bar low<div.low and close<open and delta<0; sl=div.high+buffer; tp=2-4R.
- **Claimed:** 60-70-80% probability claimed for the top divergence + low break setup; 'not 100%'.
- **Source:** [How to Use Order Flow in Trading? || Masterclass](https://www.youtube.com/watch?v=ieZ--wMeSxE) [07:08]-[09:09], [18:19]-[21:23]

## Support/Resistance Zone (3)
### Breakout-retest of horizontal resistance zone (long)
- **Style / TF:** intraday · 
- **Indicators / concepts:** support/resistance zone, breakout, retest, role reversal (resistance becomes support), trapped short sellers, short covering
- **Setup:** A horizontal zone where price previously stalled and traders shorted; price then breaks out above the zone.
- **Entry:** When price pulls back to the broken zone after the breakout (retest), expect buying from short covering, new investors adding, old investors adding on the pullback and late buyers; drawing shows price bouncing up from the zone.
- **Stop loss:** Not shown on screen (audio pending).
- **Target:** Not shown; drawing shows continuation upward to a new high after the retest.
- **Filters:** None shown.
- **Testable:** True — zone_top = rolling max(high, N) prior swing high; breakout = close > zone_top; then within K bars low <= zone_top*(1+tol) and close > zone_top -> long next bar open. Stop/target must be chosen by tester (not stated), e.g. stop below zone bottom.
- **Claimed:** None
- **Source:** [Day 88: Retest Trading Explained Simply](https://www.youtube.com/watch?v=dMQJgSv_NPI) [00:09.5]-[01:18.5]

### BankNifty 5m level/box break with 1:2 RR, executed as hedged option selling
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** one slow line overlay on the chart (looks like VWAP or a moving average; name/setting not readable), TradingView long/short position tool, TradingView price alert on a horizontal ray, support/resistance zone, consolidation box breakout, breakdown below range, credit spread (short option + far OTM hedge), fixed risk-reward
- **Setup:** On the NIFTY BANK 5m chart mark a horizontal zone (Trade 1: about 43655-43662; Trade 2: about 43680-43698) or a tight rectangle around several small candles (Trade 3: about 43740). Wait for price to break away from that zone/box.
- **Entry:** Bearish: after a 5m candle breaks below the marked zone (Trade 1 entry about 43553; Trade 2 entry about 43615) sell a near-the-money weekly CE and buy a CE 2000 points higher as hedge (sold 43300 CE + bought 45300 CE; sold 43600 CE + bought 45600 CE). Bullish: after a 5m candle breaks above the consolidation box (Trade 3 entry about 43794) sell a near-the-money weekly PE and buy a PE 2000 points lower (sold 43800 PE + bought 41800 PE). Orders are fired together from a Kite basket.
- **Stop loss:** Index-based stop just beyond the broken zone/box: Trade 1 stop about 43666 (113.35 points, 0.26%); Trade 2 stop about 43724 (about 109 points); Trade 3 stop about 43715 (about 80 points). A TradingView alert ('BANKNIFTY, 5 Crossing Horizontal Ray') is set at the level and the option position is closed manually.
- **Target:** About twice the risk on the index: Trade 1 target about 43327 (226.70 points, 0.52%, tool shows Risk/Reward Ratio 2); Trade 2 target about 43414; Trade 3 target about 43940-43955. Trade 1 was actually closed near the entry level at about 14:25 after price reversed from near the target; Trade 3 was closed at about 43948 near the target.
- **Filters:** Trades shown were opened between about 09:35 and 12:10 and closed the same day (MIS product). Weekly expiry options (1st June series) one week out.
- **Testable:** True — Approximation only (zones are hand-drawn): on 5m BANKNIFTY, box = high/low of last N (about 5-8) small-range candles; long if close > box_high, short if close < box_low; stop = opposite side of box (about 80-115 points); target = entry +/- 2*risk; exit at stop, target or end of day. Option-leg P&L needs option price data; index-only backtest tests the directional rule.
- **Claimed:** No claims on screen. Observed P&L: Trade 1 +89,888.75 (peak open profit about +2.65 lakh); Trade 2 -1,36,860; Trade 3 +1,29,823.75 on the short PE; day total on 26 May shown as -8,827.50.
- **Source:** [Learn Trading Options || Live Trading || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=uw8ZCpr3wGE) [01:54]-[06:43]

### Advisory-posted intraday NIFTY spot short (specific call, not a general rule)
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** support/resistance zone, partial booking, move stop to breakeven
- **Setup:** NIFTY near a marked zone; channel states 'long for swing point of view and short for intraday'.
- **Entry:** NIFTY SPOT short Entry: 26291 (entry activated in the posted call).
- **Stop loss:** SL: 26326.30 (above entry).
- **Target:** Target 1: 26264, Target 2: 26236 (downside targets; ~RR ~0.76:1 to T1, ~1.56:1 to T2 vs the 35.3-pt stop).
- **Filters:** Intraday only; the same instrument is held long for swing, short for intraday per the channel note.
- **Testable:** False — Not a coded strategy - these are discrete advisory numbers for one session, not a condition set derivable from OHLCV. The only generalizable rule is the trade-management step: on Target 1 hit, book partial profit and shift SL to breakeven ('risk-free').
- **Claimed:** 'Booking 220+ points on NIFTY spot'; 'NIFTY - TARGET 1 HIT', 'Heading towards TARGET 2', 'Final Target Hit - book your profits' (channel's own claims).
- **Source:** [#trading Indian Market](https://www.youtube.com/watch?v=W_XdD2EYftA) [00:14]-[01:12]

## Retracement (3)
### Fibonacci 50-61.8% retracement after a sharp drop
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fibonacci retracement (0, 0.236, 0.382, 0.5, 0.618, 0.786, 1), retracement, resistance, range then breakdown
- **Setup:** A sharp impulsive fall; draw Fibonacci from swing high (1) to swing low (0).
- **Entry:** Price mostly retraces to between the 61% and 50% levels; in the example price ranges there, takes resistance and starts falling, where a sell could have been taken.
- **Stop loss:** Not shown.
- **Target:** Not shown (example decline reached roughly the 0.382-0.236 area).
- **Filters:** Applied after a strong/powerful move ('Aapko dekhna ekdum powerful Move').
- **Testable:** True — detect impulse drop (high H to low L over n bars, size > k*ATR); zone = L + [0.5, 0.618]*(H-L); short when price enters zone then closes back below 0.5 level; n, k, stop, target undefined
- **Claimed:** Says price 'mostly' retraces to 61%-50% before falling again; no statistics shown.
- **Source:** [Learn The Tools That Real Traders Actually Use 📈](https://www.youtube.com/watch?v=Dturyxk-2mw) [00:59]-[01:24.5]

### Long at the end of a sharp retracement (box at sell-off low)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** retracement, prior high level, risk/reward box
- **Setup:** Price spikes above a prior yellow horizontal level, then drops sharply back below it to a new low (around 21:47-22:00 on 11 Jun 2026).
- **Entry:** Long box placed at the bottom of the sell-off (around 22:00); exact trigger not shown.
- **Stop loss:** Small red stop zone just below the sell-off low, with a yellow line under it.
- **Target:** Green zone above entry, roughly 3x the stop height by eye; no numbers shown. Target sits below the broken yellow level.
- **Filters:** None visible.
- **Testable:** False — Entry trigger, stop distance and target are not given numerically and the sketches are ambiguous; cannot be coded from visuals alone.
- **Claimed:** None
- **Source:** [Trading Retracement Entry Setup 📊](https://www.youtube.com/watch?v=EwtqjsJSe1I&t=31s) [00:31]

### Retracement attempt count (max 3 attempts)
- **Style / TF:** intraday · 
- **Indicators / concepts:** retracement, failed attempts, trend vs volatility
- **Setup:** Market in a breakout mood: it moves up, retraces, then repeatedly tries to go higher.
- **Entry:** No explicit entry. Stated rule: if price is at liquidity it reacts in one go (may trap 1-2 times); if it has to rise after a retracement it does so on the 2nd or at most 3rd attempt. If it still falls after 3 attempts, that is a trend in the other direction. More than 3 retracements means no trend (volatile or already negative trend).
- **Stop loss:** Not stated
- **Target:** Not stated
- **Filters:** Normally 1-2 retracements; 3 retracements is a lot and 'only BTC does that'.
- **Testable:** True — Track attempts to break a recent swing high after a pullback; if 3 attempts fail (no close above high) treat as bearish trend signal; if >3 retracements classify as volatile/no-trend. Attempt definition is not given by speaker and must be assumed.
- **Claimed:** Speaker says you can backtest it as many times as you want (no numbers given).
- **Source:** [Deep Candle Psychology | Explained With Real Examples](https://www.youtube.com/watch?v=RMVZzhA9_fU&t=49s) [00:49]

## Inside Candle (3)
### Inside candle (mother candle range) breakout long on US30
- **Style / TF:** intraday · 
- **Indicators / concepts:** inside candle, mother candle, range breakout
- **Setup:** A large green (bullish) candle forms; its high and low are marked with horizontal lines. Following candles (drawn as candle 1 and candle 2) stay fully inside that high-low range.
- **Entry:** Drawn: a green candle breaking and closing above the mother candle's high line after the inside candles. Exact trigger (close vs touch) not stated on screen.
- **Stop loss:** Not clearly shown; a word near the bottom of the drawing appears to end in 'SL', possibly placing the stop near the mother-candle low. Unconfirmed.
- **Target:** A ratio starting '1:' is written but the second number is not visible.
- **Filters:** Instrument written as US30 (Dow Jones). No time-of-day or trend filter visible.
- **Testable:** True — mother = bar i with bullish body; inside bars j>i with high<=high[i] and low>=low[i] (2 shown); long when close > high[i]; SL = low[i] (assumed, unconfirmed); TP = entry + R*risk with R unknown.
- **Claimed:** Title claims the strategy will make you profitable; no figures.
- **Source:** [This Strategy will make you Profitable! 💸](https://www.youtube.com/watch?v=fBYUIlwU_zA) [00:08]-[00:52]

### Dow Jones 5m big-body inside-candle box breakout
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** inside candle, mother candle, range breakout, box breakout
- **Setup:** Big-body candle; the next two candles must stay inside the high and low of this first candle. Draw a box from the first candle's closing high to closing low (body range).
- **Entry:** Take a trade when price closes above (long) or below (short) the box.
- **Stop loss:** 'Set target and stoploss logical'; in the chart examples the red stop zone sits on the opposite side of the box from the breakout. Exact level not stated.
- **Target:** Aim for at least 1:1.5 risk-reward.
- **Filters:** Entry time from market open till 12:00 AM. Max two trades per day. Stop trading for the day after two stop-losses. Important: after the breakout and before entry, if price moves more than 10 points against the breakout (toward the opposite side of the box), skip the trade.
- **Testable:** True — On 5m bars: mother = bar i with large body (threshold undefined, e.g. body > k*ATR); bars i+1, i+2 have high <= high_i and low >= low_i; box_hi = max(open_i, close_i), box_lo = min(open_i, close_i); long on close > box_hi, short on close < box_lo; stop = opposite box edge (assumption); target = entry +/- 1.5*risk; only entries from session open to 00:00 (exchange-time conversion needed); max 2 trades/day, halt after 2 losses; skip if price retraces > 10 points against the breakout before fill.
- **Claimed:** None
- **Source:** [Day 35: First Build Strategy, Then Psychology 🧠](https://www.youtube.com/watch?v=JJ8nq27Pg-c) [00:29-01:00]

### Inside candle range breakout (Rule No.1, body-marked mother candle)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** inside candle, mother candle, range breakout, false breakout
- **Setup:** A large candle forms; subsequent candles stay inside its range. Mark the mother candle's range from its body (body top and body bottom drawn as dashed horizontal lines), not from the wicks.
- **Entry:** Drawn example: price breaks above the upper line ('upside breakout') but then reverses and breaks below the lower line, which is captioned 'sell trade'. Exact entry trigger (close vs touch, which breakout counts) not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Captions state plain inside candle theory is not profitable on its own; an additional 'small' rule is withheld for the next reel.
- **Testable:** True — mother = bar i; hi = max(open_i, close_i), lo = min(open_i, close_i); following bars inside [lo, hi]; signal sell on first close < lo (after an upside break that failed back inside, per drawing), buy on close > hi. Stop/target undefined.
- **Claimed:** Overlay text 'Reasons for a 60%+ win rate' (unverified, rule incomplete).
- **Source:** [Day 36: Learn The Advanced Inside Candle Setup 📊](https://www.youtube.com/watch?v=XDCW2kXVbc8) [00:20-00:45]

## Trendline Break (3)
### Trendline break + demand-box retest long (shown as example, not taught)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** trendline, horizontal levels, trendline break, retest of demand zone, event volatility
- **Setup:** Price in a downtrend under a descending trendline, breaks above it, then pulls back into a marked pink box (support zone) around 12:15-12:20.
- **Entry:** Long at the pink box after the trendline break (visual only).
- **Stop loss:** Below the pink box / near the lower blue line (red zone of the position tool).
- **Target:** Upper green zone of the position tool, roughly 2-3x the risk by box size (not stated).
- **Filters:** Trade was held into a news/event candle; outcome was a spike up then a violent reversal through the stop.
- **Testable:** False — Visual-only example; trendline and zones hand-drawn, instrument unknown, no stated rules.
- **Claimed:** None
- **Source:** [Event trading in Traders Battle🤣 #trading](https://www.youtube.com/watch?v=KeQb4YhLcIA) [00:00-00:21]

### Gold intraday short on rising-trendline break
- **Style / TF:** intraday · 1m, intraday (exact TF unreadable), 1d
- **Indicators / concepts:** trendline break, rejection wick at high, support level, risk-reward box
- **Setup:** Visual only: rising intraday trendline drawn under a choppy range on gold; daily chart showed rally top with large rejection wick, price later retesting the high area.
- **Entry:** Visual only: short taken after price broke below the rising blue trendline (exact trigger not stated on screen).
- **Stop loss:** Visual only: small red risk zone just above entry on the position tool.
- **Target:** Visual only: green profit zone several times larger than the risk zone (high RR implied, not stated numerically).
- **Filters:** None legible.
- **Testable:** False — Not testable as shown: trendline is hand-drawn and entry/stop/target values are not legible; a proxy could use a regression/swing-low trendline break on 1-5m bars, but that would be outside knowledge.
- **Claimed:** Overlay claims '$21,000+ booked live on YouTube' on this gold trade.
- **Source:** [$21000+ Booked live on YouTube in Gold!  #trading #gold](https://www.youtube.com/watch?v=VPIGVS62ZME) [00:00]-[01:03]

### Call buy after falling-trendline break holding support zone (volatile market)
- **Style / TF:** scalping · 
- **Indicators / concepts:** EMA (two, lengths not labelled), trendline break, support zone, volatility spike, averaging into position
- **Setup:** After a large two-sided spike, FINNIFTY spot breaks above a falling trendline and holds a pink support zone (~23690).
- **Entry:** Call bought near 53.5 premium as price recovers above the zone; position doubled from 5,000 to 10,000 qty while in drawdown.
- **Stop loss:** Not shown.
- **Target:** Not shown; exited on a strong green option candle to ~62-64, half (5,000) first then the rest.
- **Filters:** Title: high-volatility market.
- **Testable:** False — Zones and trendline are hand-drawn and the entry trigger, stop and target are not stated; adding to a losing position is not a codable rule from what is shown.
- **Claimed:** Trade +1,04,356.25; day total ₹1,13,972.50 including a -27,530 loss.
- **Source:** [Scalping in volatile market #banknifty](https://www.youtube.com/watch?v=YCGinxzOgq8) [00:01]-[00:57]

## Market Structure (3)
### Trend pullback (point 5) entry on rejection candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** market structure, higher high / higher low, pullback, rejection candle
- **Setup:** Uptrend with four clear swing points: 1 low, 2 high, 3 higher low, 4 higher high (caption '4 point clear'). Mirror for downtrend: 1 high, 2 low, 3 lower high, 4 lower low.
- **Entry:** Buy at the pullback low after point 4 (point 5) when a rejection candle forms there (caption 'hai to 5th ... buy karni hai', label 'Rejection Candle'). Downtrend: sell at the pullback high (circled 5) after point 4.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Need the 1-2-3-4 structure to be clear first.
- **Testable:** True — Detect zigzag swings; require HL then HH (L1<H2, L3>L1, H4>H2). After H4, wait for a pullback and a bullish rejection candle (long lower wick, e.g. lower_wick >= 2*body) while low stays above L3; buy on close. Mirror for shorts. Stop/target must be assumed (e.g. below the rejection candle low) since none is shown.
- **Claimed:** None
- **Source:** [Day 51: Rejection Candle Vs Power Candle In Breakouts 📊](https://www.youtube.com/watch?v=mlrWUBI_Bp8) [00:08-00:17]

### Swing structure trend bias (HH-HL buy / LH-LL sell)
- **Style / TF:** swing · 
- **Indicators / concepts:** market structure, higher high, higher low, lower high, lower low, trendline, break of structure, change of character
- **Setup:** Uptrend = sequence of higher highs and higher lows (each swing high above the previous swing high, each swing low above the previous swing low). Downtrend = lower highs and lower lows.
- **Entry:** Captions: in HH-HL formation 'buy kar sakte ho' (you can buy); in LH-LL formation 'sell karna'. No precise candle trigger shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Trade only in direction of current structure (bias).
- **Testable:** True — Detect swing pivots (e.g. fractal N bars left/right). If last pivot high > previous pivot high and last pivot low > previous pivot low -> bias=long; if both lower -> bias=short; else neutral. Use as directional filter; entry/exit rules must be added since none were given.
- **Claimed:** None
- **Source:** [Day 93: Higher High And Higher Low Explained](https://www.youtube.com/watch?v=nKd4HWjje2Q) [00:08]-[01:25]

### Type I: sell red rejection candle when price returns to its breakdown zone, confirmed by break of low (CHoCH)
- **Style / TF:** intraday · 
- **Indicators / concepts:** market structure, resistance zone, pullback, change of character (CHoCH), risk-reward
- **Setup:** Price falls from a high through a horizontal zone (two lines), forms a low, then rallies back up into that same zone (drawn label 'Bearish').
- **Entry:** A red candle forms at the zone; caption 'yahan pe mujhe sell' (I sell here).
- **Stop loss:** Not stated; an RR box/arrow ('RRR') is drawn starting at the red candle.
- **Target:** Price drawn falling through the line at the prior low, marked 'CHoCH'; exact target not stated.
- **Filters:** Caption at the low says 'Yahan pe bottom hai. Poor quality' (meaning not explained in audio).
- **Testable:** False — Zone is hand-drawn and stop/target are not given; rough approximation: prior breakdown level L; price returns to L after a swing low; bearish candle at L -> short; CHoCH = close below the swing low. Parameters unspecified.
- **Claimed:** None
- **Source:** [How to Read Trading Charts? #trading #forex](https://www.youtube.com/watch?v=Np7prJZnJQo) [00:26]-[00:35]

## Trend (3)
### Gold trend + trap: long after sweep below support level in uptrend
- **Style / TF:** intraday · 
- **Indicators / concepts:** EMA 21 (listed on chart but hidden), trend, trapped traders, liquidity sweep below level, reclaim, risk-reward 1:2
- **Setup:** Uptrend (series of higher swing lows visible). A horizontal level (purple, 2,898.449) drawn at prior swing lows.
- **Entry:** After price wicks below the level and closes back above it, long entry box starts at 2,900.735.
- **Stop loss:** 2,896.525, below the low of the sweep wick.
- **Target:** 2,909.136 (about 2x the risk; Telegram post calls it a 1:2 target); later 'book full profits at double top rejection'.
- **Filters:** Trade direction must match the trend ('Understand TREND'); traders going against the trend are the ones trapped.
- **Testable:** True — trend = higher swing lows (or close > EMA21); level = recent swing low; signal when low < level and close > level in uptrend; entry next bar; SL = sweep-bar low - buffer; TP = entry + 2*(entry-SL). Level-selection and trend definition are inferred from the chart, not stated.
- **Claimed:** Two 2-lot XAUUSD buys shown closed at +1,793.80 and +1,819.00; Telegram: 'Easy 1:2 Target done with almost 90 pips move'.
- **Source:** [Gold Strategy!  Telegram Link in Instagram BIO - Follow Anish Singh Thakur Instagram](https://www.youtube.com/watch?v=P484n3fGrEI) [00:04]-[00:45]

### Contestant swing entry: 4H close below 50 EMA (EURUSD short)
- **Style / TF:** swing · 4h
- **Indicators / concepts:** EMA 50, trend
- **Setup:** 50 EMA indicates downtrend.
- **Entry:** Sell after a 4H candle closes below (breaks) the EMA.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None
- **Testable:** True — on 4h: if close crosses below EMA50 and EMA50 sloping down -> short.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 1 || Booming Bulls](https://www.youtube.com/watch?v=vQ33R1JwjFs&t=245s) [04:05]

### Do not buy support against trend (pending targets below)
- **Style / TF:** intraday · unknown
- **Indicators / concepts:** horizontal support, trend, liquidity area, pending targets, risk-reward
- **Setup:** Prevailing downtrend; price pulls back up after a drop and prints red/rejection candles; horizontal support below is an 'area of liquidity' and the trend's targets are still 'pending'.
- **Entry:** Drawing implies the opportunity is in the trend direction (down arrow toward support), not a 'Support Buy'; exact trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Support line / liquidity area below (down arrow drawn to it).
- **Filters:** Checklist written: (i) trend, (ii) targets pending, small R:R, clean(?).
- **Testable:** False — Untestable as shown: labels partially illegible and no exact entry/stop. Rough idea: in a downtrend, avoid long signals at support until the prior downside target is reached.
- **Claimed:** Handwritten '90%' near 'Area of liquidity' and '80%' with an X next to 'Support Buy' (meaning unclear without audio).
- **Source:** [Market strategy☠️ #market #strategy #trading #trader](https://www.youtube.com/watch?v=u1l9ZeKj88A) [00:01]-[00:46]

## Candlestick Pattern (3)
### Black Marubozu (seller-conviction candle)
- **Style / TF:** intraday · 
- **Indicators / concepts:** candlestick pattern, marubozu, seller conviction
- **Setup:** Not stated.
- **Entry:** Not stated; only the candle definition is shown: long down (red) body with no upper or lower shadow, read as strong conviction by sellers.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None shown.
- **Testable:** True — black_marubozu = close < open and (high - open) <= eps*range and (close - low) <= eps*range and body >= k*avg_body(N); eps, k, N not given in the video. Use as a bearish-conviction flag only.
- **Claimed:** None
- **Source:** [Black Marubozu Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=RT8HYea7MyU) [00:02-00:13]

### Three Black Crows (bearish three-candle pattern)
- **Style / TF:** swing · 
- **Indicators / concepts:** candlestick pattern, three black crows, bearish
- **Setup:** Not stated (no prior-trend condition shown).
- **Entry:** Not stated; only the pattern definition: three consecutive bearish long-bodied candles, each opening within the previous candle's real body and closing lower than the previous candle, with short or no shadows.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None shown.
- **Testable:** True — for i in [t-2, t-1, t]: close[i] < open[i] and body[i] >= k*avg_body(N) and wicks small; for i in [t-1, t]: close[i-1] <= open[i] <= open[i-1] and close[i] < close[i-1]. k, N, wick tolerance not given.
- **Claimed:** None
- **Source:** [Three Black Crows Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=TOdBa9nCgOg) [00:04-00:13]

### Hanging Man at resistance with next-candle confirmation
- **Style / TF:** swing · 
- **Indicators / concepts:** candlestick pattern, hanging man, resistance, reversal confirmation
- **Setup:** Hanging man candle (small real body, long lower shadow, little or no upper shadow), usually observed at a resistance.
- **Entry:** Not explicitly stated as an entry; the rule shown is that the pattern is only a warning and becomes a valid reversal only if price moves lower on the next candle.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Location at resistance (how resistance is defined is not shown).
- **Testable:** True — hm[t] = body[t] small vs range[t] and lower_wick[t] >= k*body[t] and upper_wick[t] <= eps*range[t] and high[t] near resistance (e.g. N-bar high); confirmed if close[t+1] < close[t] (or low[t+1] < low[t]). k, eps, resistance definition and confirmation measure not given.
- **Claimed:** None
- **Source:** [Hanging Man Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=Xru44GFJpyw) [00:05-00:13]

## Pyramiding (3)
### Pyramid only on a new high after the breakout (A+ add)
- **Style / TF:** intraday · 
- **Indicators / concepts:** pyramiding, breakout, resistance line, pullback below entry, new high, A+ setup
- **Setup:** Price rises in steps to a horizontal resistance line and breaks above it; initial BUY on the breakout candle (circle drawn where the candle crosses the line). After entry price makes a swing high (marked with a purple horizontal line) and then pulls back, in the sketch even below the breakout line, without hitting the SL drawn far below.
- **Entry:** Initial entry: BUY on the breakout candle through the resistance line. Add (pyramid): not while price is falling or below the entry (text: will not put in even 1 rupee until then); add when a green candle breaks above the previous swing high and makes a 'New High' (labelled A+ and ticked). A green candle reclaiming the original breakout line after the dip is also ticked (labelled side 'A'), apparently a lower-grade point.
- **Stop loss:** A single 'SL' line drawn well below the breakout level and below the pullback low; exact placement rule not shown.
- **Target:** Not shown.
- **Filters:** No adding during the pullback/drawdown phase (down arrows drawn on the falling leg).
- **Testable:** True — level = highest high of last N bars (N not given). Enter long when close > level. Track swing_high = highest high since entry. If price then pulls back (close < swing_high for >= k bars), add one unit only when close > swing_high (new high). Never add when close < entry price. Stop = fixed level below entry (e.g. below the pre-breakout swing low; not specified). N, k, add size and stop distance are assumptions, not given in the video.
- **Claimed:** None
- **Source:** [When should you Pyramid your Trade? #trading](https://www.youtube.com/watch?v=w-IkjviCscc) [00:08]-[00:56]

### Base-box long with pyramiding (adding lots on pullback into the base)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** pyramiding, consolidation base, demand zone, adding to winners, risk-reward
- **Setup:** Sharp sell-off makes a low, then price moves sideways in a tight range; a grey/purple box is drawn around the base from the low to the top of the range.
- **Entry:** Initial long inside the base (position tool starts at the top of the box). Quantity is increased when price dips back into the box and turns up (blue drawn V and circles inside the box at [00:31]-[00:45]); captions 'INCREASED 10 LOTS', total '40 LOTS'.
- **Stop loss:** Below the base box (red zone under box; label 'Stop: 9.131 (0.201%)').
- **Target:** Fixed target at later high (label 'Target: 29.790 (0.655%)'); risk/reward ratio shown about 3.26.
- **Filters:** None stated on screen.
- **Testable:** False — Not reliably codable: box boundaries are hand-drawn and the add-on rule (how far into the box, how many lots per add) is not stated. Rough idea: after N-bar range forms post sell-off, buy at range, add size on retest of range, stop under range low, target 3R.
- **Claimed:** Title claims a $67,000 trade; on-screen labels show closed P&L target with qty 10951 and R:R 3.26.
- **Source:** [Let's break down my $67000 trade and learn the Power of Pyramiding!](https://www.youtube.com/watch?v=Wr22GXTl3a0) [00:10]-[01:01]

### Pyramiding on re-breakout with a tighter shared stop
- **Style / TF:** intraday · 
- **Indicators / concepts:** pyramiding, breakout, retest / re-breakout, stop tightening, risk-reward ratio
- **Setup:** Price rallies up to a horizontal level and breaks above it (first entry on the breakout candle, original stop SL far below, sketch labels the distance 10). Price then falls back below the level and turns up again.
- **Entry:** Add a second position when price breaks back above the same level (second green candle in the sketch).
- **Stop loss:** New stop SL1 just below the second entry / re-breakout candle; sketch shows an arrow from the first entry to SL1 too, i.e. the stop for the first position is moved up from SL to SL1. Sketch numbers next to SL1: +3 and +2 (small per-position risk).
- **Target:** Sketch shows upward arrows labelled about +20 (first entry) and about +28 (second entry, digit partly unclear); opening caption: 'Double se bhi jyada' (more than double). No fixed RR number is written.
- **Filters:** None visible.
- **Testable:** True — level = prior swing high / resistance; e1: close crosses above level -> long 1 unit, sl = swing low before breakout. If price closes back below level and later closes above level again: add 1 unit (e2), set sl for both units = low of the re-breakout candle (SL1). Compare total R vs single-entry baseline. Level definition, add size and exits are assumptions - not specified in frames.
- **Claimed:** Caption 'Double se bhi jyada' (more than double) - appears to refer to the reward/RRR versus a single entry; no statistics.
- **Source:** [How Pyramiding can help you increase your RRR!](https://www.youtube.com/watch?v=WXcMfpXBX5c) [00:06]-[00:52]

## Breakdown (3)
### HTF breakdown then sell new low on 15m
- **Style / TF:** intraday · 30m, 15m
- **Indicators / concepts:** breakdown, new low
- **Setup:** 30m shows market has already broken down.
- **Entry:** Sell on a new low on 15m.
- **Stop loss:** Not stated; moved out at breakeven after target 1 for risk management.
- **Target:** Target 1 hit; full target later hit after he was out.
- **Filters:** None stated.
- **Testable:** True — 30m close below prior swing low; on 15m enter short on break of latest low; TP1 at 1R (assumed unspecified), move SL to BE.
- **Claimed:** None
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28&t=243s) [04:03]

### Breakdown-retest-new-low short (crude oil)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** breakdown, retest, new low
- **Setup:** Level breaks down, then price retests it.
- **Entry:** Sell when a new low is made after the retest (taken on the open candle).
- **Stop loss:** Not specified.
- **Target:** Not specified; target often reached quickly, sometimes beyond plan.
- **Filters:** Speaker says this is the only crude oil strategy he kept because it gives good results.
- **Testable:** True — Close below support -> wait for price to retrace to support -> short on break of the retest swing low; SL above retest high; TP 2R.
- **Claimed:** Called the one crude strategy still giving good results.
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA&t=366s) [06:06]

### Horizontal level breakdown with retest (diagram)
- **Style / TF:** swing · 
- **Indicators / concepts:** horizontal support/resistance, breakdown, retest, support turned resistance
- **Setup:** Price makes a horizontal support level, then breaks below it.
- **Entry:** Diagram marks the 'Retest' of the broken level from below (arrow pointing down); exact entry rule not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown; diagram shows price continuing lower after the retest.
- **Filters:** None shown.
- **Testable:** True — support = recent swing-low level; breakdown = close < support; retest = later bar high >= support and close < support; short on retest bar close. Stop/target not stated, so must be chosen by tester (e.g., stop above retest high).
- **Claimed:** None
- **Source:** [Traders Mindset? || Psychology Series || Episode - 2 || Anish Singh Thakur](https://www.youtube.com/watch?v=zRW8nL1Sjtc) [06:25]-[06:35]

## Option Selling (3)
### Sell near-ATM BANKNIFTY put when futures trend up on multiple timeframes and the put is below its moving averages
- **Style / TF:** scalping · 1m, 5m, 15m
- **Indicators / concepts:** 2 moving averages (blue fast, maroon slow; type and periods not visible), option selling, multi-timeframe trend check, stop-limit order as stop-loss, trail stop to breakeven
- **Setup:** BANKNIFTY futures making higher highs on 1m, 5m and 15m charts. The near-ATM put (47400 PE with futures about 47,360) on 1m is in a steady downtrend, trading below both moving averages, with the fast average below the slow one.
- **Entry:** Sell the put at market (60 lots / 900 qty, filled 217.80) when the put shows a small green bounce candle toward the fast average after the decline (09:50 clock time).
- **Stop loss:** Stop-limit BUY order at 230.05 stop / 231.00 limit (about 12 points above entry), placed above the recent swing high near the slow average. When the premium fell to about 192, the stop was moved down to 217.00 stop / 218.00 limit, about at entry.
- **Target:** No fixed target shown. Exited the full 900 qty at market at 182.85-182.95 (about 35 points) after a long red candle (09:56 clock time).
- **Filters:** Expiry-day weekly option (21 FEB). Trade taken about 09:50 IST, roughly 35 minutes after the open. Futures trend checked on 1m, 5m and 15m before entry.
- **Testable:** True — Needs option OHLCV. On 1m: fut_up = BANKNIFTY futures close > open of day and higher highs on 1m/5m/15m; put below MA_fast and MA_slow with MA_fast < MA_slow; entry = short put at close of first green candle after a decline; stop = recent swing high + buffer (about 5% of premium); when price is about 10% below entry, move stop to entry; exit on discretionary market order (or test a fixed % target). MA type and periods must be assumed.
- **Claimed:** Single trade shown: sold 900 at 217.80, bought back at about 182.9, closed P&L ₹31,376.25.
- **Source:** [Master Scalping ||How to Trade on Phone ||  ~ Mayank Raj](https://www.youtube.com/watch?v=C-DuAT2WvuQ) [02:37]-[10:22]

### Sell index put options below short MAs with buy-stop above swing high
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** two moving-average lines (settings not readable), option selling, trend following on premium chart, trailing stop-loss
- **Setup:** Option premium chart (put) is falling and trading below its two short moving averages after a sharp drop.
- **Entry:** Short the put (Nifty 21300 PE x1800, BankNifty 48000 PE x600) while premium is below the MAs; additional short of 600 BankNifty put added on a pullback (sell stop-limit ticket shown ~255).
- **Stop loss:** Buy stop-limit order placed above the recent premium high / above the MA cluster (Nifty put ~66-67, BankNifty put ~255-262), trailed down as premium falls.
- **Target:** Buy-limit target far below (Nifty put ~49.90, BankNifty put lower level); position tool shows large reward area.
- **Filters:** Expiry-week contracts; trades shown around 14:48-15:00 IST.
- **Testable:** False — Partially codable on option premium OHLCV: if close < MA_fast and MA_fast < MA_slow, short; SL = recent swing high; trail SL to each new lower swing high; TP = fixed lower level. MA settings and exact levels not visible; needs option data.
- **Claimed:** Closing positions screen: total day P&L about +52,716.75 (on-screen counter '52,...').
- **Source:** [Live trading banknifty option #trading #sharemarket #stockmarket #banknifty #nifty](https://www.youtube.com/watch?v=EfyOf6DE9Dg) [00:00]-[00:57]

### Sell BANKNIFTY put with a tight stop and wide target (futures holding above a demand zone)
- **Style / TF:** scalping · 1m, 5m
- **Indicators / concepts:** two moving averages (lengths not shown), option selling, demand zone, trend line, risk-reward box, stop-limit order
- **Setup:** Visible only: BANKNIFTY futures bounce from a purple shaded zone (about 48000-48020) and trade back toward a horizontal level near 48104; a rising trend line is drawn under the lows.
- **Entry:** Not stated. Short the 28 DEC 48000 PUT around 330-334 (600 qty per order, 1,800 total).
- **Stop loss:** A buy stop-limit order sits just above entry (red box, roughly 8-9 points on the option, about 2.6%; numbers barely legible).
- **Target:** Green box drawn about 50-55 points below entry (about 16-17%; the risk/reward tool label appears to read about 6.4). Position was closed in parts around 317 average.
- **Filters:** Trade taken in the morning around 10:30-11:10.
- **Testable:** False — Not codable as shown: the entry trigger and the zone rules are not stated. Visible structure only: short put when futures hold above a marked zone, stop = entry + ~2.6%, target = entry - ~16%.
- **Claimed:** P&L screen shows Rs 30,433.50 on 1,800 qty (sell avg 334.29, buy avg 317.38).
- **Source:** [Banknifty option trading #banknifty #nifty #trader #trading #sharemarket #stockmarket](https://www.youtube.com/watch?v=urM9bzeHbrg) [00:00]-[00:54]

## Supply/Demand Zone (2)
### Zone + EMA candle-close continuation with two targets
- **Style / TF:** intraday · 3m, 5m, 15m
- **Indicators / concepts:** EMA 200, EMA 50, supply/demand zone, candle close confirmation, partial booking, breakeven stop
- **Setup:** Price at a marked horizontal zone (purple box) with EMA nearby; for shorts price below/rejecting zone and EMA (Adani, Bajaj Finance, NIFTY under descending trendline); for longs price above zone (Tata Motors, Bitcoin).
- **Entry:** Telegram text: sell entry if a good red candle closes below the zone; buy entry if a good green candle closes above the zone.
- **Stop loss:** Beyond the opposite side of the zone (red box in position tool). Example Adani: entry 2552, SL 2579.10. Tata Motors stop 3.75 (0.51%).
- **Target:** Two targets. Adani: T1 2529, T2 2501. Adani Port: entry 1407, SL 1394.15, T1 1423, T2 1444. NIFTY spot: entry 24743, SL 24773.75, T1 24716, T2 24692. At Target 1 book partial profits and shift SL to breakeven ('make this trade risk free'). Tata Motors target 5.70 (0.78%), RR 1.52.
- **Filters:** Trade direction with EMA side; trendline used on NIFTY and Bajaj Finance.
- **Testable:** True — Define zone = recent consolidation high/low box; short when close < zone_low and close < EMA(50 or 200) with a strong bearish body; SL = zone_high; T1 = entry - 1R (book 50%, SL->entry), T2 = entry - ~2R. Mirror for longs. Zone definition is discretionary.
- **Claimed:** Broker screenshots: Adani Ent Oct fut +73,770; Bajaj Finance Oct 1000 PE +8,062.50; Tata Motors Oct 700 CE +14,400; NIFTY 07 Oct 24650 PE -52,893.75; US30 buy -1,002.61; EURUSD sells +335.82 and +1,233.17; XAUUSD sell -19.26.
- **Source:** [My Trades This Week | Real P&L + Strategy Breakdown](https://www.youtube.com/watch?v=-wk-jFAtPL0) [01:23]-[06:00]

### Gold sniper pullback entry into demand zone / fair value gap
- **Style / TF:** scalping · 5m, 15m
- **Indicators / concepts:** supply/demand zone, order block, fair value gap, break of structure, pullback entry
- **Setup:** Price makes a sharp impulsive move; a grey zone (order block / demand zone) and a fair value gap are marked. Wait for price to pull back into the zone.
- **Entry:** Buy ('sniper entry') on the pullback into the marked demand zone / fair value gap after the breakout; stated verbally, not with a precise numeric trigger
- **Stop loss:** Below the demand zone (red box on chart)
- **Target:** The level / zone above; green target box; stated RR roughly 1:3 on the order ticket, claimed up to 1:10 on exit
- **Filters:** Intraday Gold session; references 'Wednesday' / afternoon timing
- **Testable:** False — Entry depends on discretionary hand-drawn zones and 'sniper entry' judgement; not reproducible from OHLCV alone
- **Claimed:** '$14,000+ booked live'; terminal shows Profit 14,720.00 on XAUUSD buy 10 lots (4838.21 -> 4852.93); caption '1:10 kar liya'
- **Source:** [$14000+ Booked live on YouTube 🚀 #trading](https://www.youtube.com/watch?v=VPPqYos1Xlc) [00:08]-[01:10]

## Range Breakout (2)
### Gold range breakout-retest long with breaker block scale-in (1m scalp)
- **Style / TF:** scalping · 1m, 5m, 1h
- **Indicators / concepts:** liquidity heatmap, order flow / delta, gamma call wall, volume, range breakout, retest, liquidity sweep, order block, breaker block, fair value gap, absorption
- **Setup:** Gold ranged all day, broke out of the range high/low and retested; liquidity grabbed below; bias bullish. Price action, order flow and heatmap (more liquidity above) all pointed to buy, despite a visible 5m double-top 'sell setup'.
- **Entry:** Wait for a green candle to close at the level, then enter on break of that candle's high; small initial quantity. Add quantity above a marked line / when the 1m order block breaks and becomes a breaker block, and again on its retest.
- **Stop loss:** Initially below the level; later moved to breakeven, then deliberately widened ~$2 below the liquidity low (treated as the 'genuine' SL) because price was hunting liquidity — re-entry after a stop-out was ruled out, so $2 extra was preferred over a second $5 SL.
- **Target:** Heatmap liquidity above (~4152, 4157, '$5 above'), day high; book partially, then trail on 5m retest levels / FVG that should not break.
- **Filters:** US market opening time; plan for possibly two SLs on breakouts because stops get hunted before breakouts.
- **Testable:** False — Discretionary; relies on heatmap, order flow and on-screen levels. Only the generic 'enter on break of high of a green confirmation candle at level' piece is codable.
- **Claimed:** Trade made roughly $40k-60k+ (title claims $60,000+); speaker says this kind of hold-through usually fails for him '99% of times'.
- **Source:** [Psychology Behind My $60,000+ Gold Trade.](https://www.youtube.com/watch?v=1UZ-_nwjSDY) [03:02]-[20:22]

### 15m consolidation-box breakout (Nifty/BankNifty)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** range breakout, support/resistance levels, consolidation after spike
- **Setup:** After a sharp spike and reversal, price consolidates inside a shaded rectangle; dashed horizontal levels marked above and below the box.
- **Entry:** Not stated on screen; drawn arrow on BankNifty points up from the top of the range toward the next levels, implying a long on upside breakout.
- **Stop loss:** Not shown.
- **Target:** Next dashed levels above (BankNifty 41410 / 41998 / ~42408 drawn on chart).
- **Filters:** None visible.
- **Testable:** False — Visual-only: box boundaries drawn by hand; entry/stop not given. Could approximate as N-bar range breakout on 15m, but the rule is not stated.
- **Claimed:** None
- **Source:** [Nifty Breakout? || Market Analysis for Tomorrow || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=IG0tXTzejU8) [02:52]-[06:41]

## Smt Divergence (2)
### Bearish SMT divergence between correlated pairs (with confirmations)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** correlation coefficient, SMT divergence, higher high vs lower high, correlated pairs, common driver (USD), liquidity sweep, market structure shift
- **Setup:** Two positively correlated pairs that share a common driver (example EUR/USD and GBP/USD, both driven by USD). Pair A breaks its previous high and makes a new high (HH) while pair B fails to break its corresponding previous high (LH). Speaker: this mismatch can be seen as a potential bearish SMT divergence signal, hinting that upside momentum is weakening.
- **Entry:** Never on divergence alone. Speaker says a professional waits for a liquidity sweep, a market structure shift and other confirmations; on-screen checklist: SMT divergence + liquidity sweep + market structure shift -> 'Entry ready' at 3/3. Exact trigger candle not stated or shown.
- **Stop loss:** Not stated or shown.
- **Target:** Not stated; graphic only marks 'potential reversal' downward.
- **Filters:** Correlation between the two pairs must hold; speaker warns correlation will not always be stable. On-screen gauge example: +0.92 normal, +0.52/+0.51 drifting, +0.12 flagged 'UNSTABLE'. A '15M' label appears on the EUR/USD sweep panel only.
- **Testable:** True — For pairs A,B on the same timeframe: prevHighA, prevHighB = last confirmed swing highs at aligned times; bearish SMT if high_A > prevHighA and max(high_B since prevHighB) < prevHighB within the same window. Confirm: liquidity sweep (wick through a recent swing level then close back) and MSS (close below last swing low). Require rolling corr(returns_A, returns_B, N) high (example ~0.9; threshold not stated). Stop/target must be chosen by tester.
- **Claimed:** None; speaker says there is no guarantee.
- **Source:** [SMT Divergence Explained 🔥 | Smart Money Concepts (SMC) in Forex Trading](https://www.youtube.com/watch?v=2vpuDzAhCLU&t=26s) [00:26]

### SMT divergence between correlated assets
- **Style / TF:** intraday · 
- **Indicators / concepts:** SMT divergence, correlation
- **Setup:** Compare two correlated assets (gold vs silver, EURUSD vs GBPUSD, Nasdaq vs Dow Jones). One makes a higher high while the other makes a lower high (or mirror at lows).
- **Entry:** Take the reversal expecting a bigger move; the less liquid asset (silver, Dow) tends to show the divergence first.
- **Stop loss:** Not stated.
- **Target:** Not stated; 'big moves'.
- **Filters:** Not 100% reliable.
- **Testable:** True — if assetA makes new swing high and assetB fails to exceed its prior swing high in same window: bearish SMT -> short signal.
- **Claimed:** Does not work 100% of the time.
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=2273s) [37:53]

## Breaker Block (2)
### Breaker block retest
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** breaker block, order block
- **Setup:** A bullish order block fails (price breaks below it) or a bearish order block fails (price breaks above it); the OB flips role.
- **Entry:** Trade in break direction on retest of the broken OB, or directly on the breakout.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Retest is safer: fewer trades but higher quality/win rate; direct breakout entry gives some extra targets but lower win rate.
- **Testable:** True — if close < bullish_ob_low: breaker; short when price retraces to ob_low and rejects.
- **Claimed:** Win rate is definitely lower without waiting for the retest.
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=1720s) [28:40]

### 1-minute breakout scalp on open candle (wick-based levels)
- **Style / TF:** scalping · 1m, 15m
- **Indicators / concepts:** breaker block, order block retest, new high breakout, wick-based levels
- **Setup:** Price at support/zone after consolidation and breakout (or broken order block retested). Levels marked using wicks.
- **Entry:** On 1m enter on the open (live) candle as soon as price breaks the wick-based level / new high (or below wick for shorts) — no need to wait for close. On 15m wait for candle close; on 5m waiting for close also makes sense.
- **Stop loss:** Not specified numerically; breakeven considered at 50% of target.
- **Target:** Not specified numerically (examples hit 'big target' within two candles).
- **Filters:** Keep risk-per-trade constant (e.g. ~5,000) regardless of points.
- **Testable:** True — 1m bars: if high > level (wick-based prior high) -> buy stop at level+tick; sl below zone; move sl to entry when price reaches 50% of target distance (avoid too tight).
- **Claimed:** Example risked ~5,000 to make ~10,000; another ~$7,000 gain.
- **Source:** [Gold Trading Plan This Week || Trade Logic Series](https://www.youtube.com/watch?v=bwDoe0lH0Dw) [03:02]-[05:04], [08:08]

## Resistance / Supply Zone (2)
### Failed breakout above resistance zone, short on return below (swing)
- **Style / TF:** swing · 
- **Indicators / concepts:** curved average line under the zone (unlabelled), resistance / supply zone, false breakout wick, rejection, multiple targets
- **Setup:** Price trends up into a horizontal shaded zone and ranges along it; then one push spikes above the zone leaving long upper wicks (circled on chart).
- **Entry:** Short once price falls back below the zone and down to the curved line beneath it (NIFTY signal: entry 25688).
- **Stop loss:** Above the zone / above the spike (NIFTY signal: SL 25795.60, about 108 points above entry).
- **Target:** Three fixed targets below (NIFTY signal: T1 25536, T2 25439, T3 25306; roughly 1.4R, 2.3R and 3.5R from the shown levels).
- **Filters:** None visible; signals are labelled 'Swing'.
- **Testable:** False — Not directly testable: the zone is hand-drawn and the line under it is unlabelled; entry trigger is inferred from the chart, not stated.
- **Claimed:** Positions screen shows NIFTY MAR FUT short (qty -4030, avg 25,844.96) at +11,34,315 and total P&L +14,24,689.15; chart frames show price reaching the targets.
- **Source:** [Best technical setup for Indian Market🚀 #trading #nifty](https://www.youtube.com/watch?v=6EaGJoDm26c) [00:13-00:48]

### GBPUSD intraday short from marked resistance zone with staged targets
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** resistance / supply zone, rejection after push into zone, staged targets, risk-free after target 1, trailing
- **Setup:** Price rallies intraday into a blue rectangle drawn across the prior high area (green band at the top of the chart). Telegram sequence on screen: 'Be ready' then a note that a sell opportunity may come in GBPUSD.
- **Entry:** Short position tool placed just under the zone after price stalls there; Telegram message 'Activated'. Statement fills: sell 3.33 lots at 1.31486 and sell 10 lots at 1.31278.
- **Stop loss:** Red box of the position tool sits above the zone high (exact price not legible).
- **Target:** Large teal target box, visually several times the stop distance. Messages: first target done -> make the trade risk free; second target hit -> can book profits, trailing the remainder; later 'Booked full profits'. Both statement legs closed at 1.31084.
- **Filters:** Time axis shows the move between roughly 13:00 and 15:00 on 12 Nov 2025 (chart time zone unknown).
- **Testable:** False — Not testable as shown: the zone is hand-drawn and the entry trigger is not defined on screen. Management part is codable once an entry exists: at T1 move stop to entry; at T2 close part; trail remainder.
- **Claimed:** Statement screenshot: GBPUSD sell 3.33 lots 1.31486 -> 1.31084 = +1,338.66; sell 10 lots 1.31278 -> 1.31084 = +1,940.00; total profit 3,278.66 USD (2025.11.12).
- **Source:** [#trading is Hard ; but Keep Going 💪🏻](https://www.youtube.com/watch?v=7foSFGDtIOI) [00:24]-[00:41]

## Liquidity Hunt (2)
### Fade news-driven breakout at extreme top: engulf the bullish engulfing
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity heatmap, order flow (passive vs aggressive orders), liquidity hunt, trap, engulfing candle, order block
- **Setup:** Gold breaks out technically while news is positive (where traders get trapped); price reaches a heatmap liquidity cluster/top with many passive buy orders resting.
- **Entry:** Sell only when price closes below the red line (low of the bullish engulfing candle), i.e., the engulfing candle is itself engulfed, even if by multiple candles. Placed as a 10-lot sell. Add 5 lots if price returns to an order block above.
- **Stop loss:** About $6-8 above (day's top); ~$8000 risk on 10 lots; SL kept in system during news.
- **Target:** TP left open; trailing stop (blue line) used; booked at a liquidity area after a large move.
- **Filters:** Do nothing (neither buy nor sell) until the red line breaks. Do not change the trade because of news (e.g., Trump live).
- **Testable:** True — after bullish engulfing candle E at new intraday high: short when close < low[E]; stop = high of day + buffer; trail stop by swing highs.
- **Claimed:** $100k booked on Exness with ~$2000-15000 risk stated; $25k on Superior; total ~$125k.
- **Source:** [Psychology Behind My $125,000 Gold Trade || Live Trading](https://www.youtube.com/watch?v=6jiD-AwViKA&t=243s) [04:03]

### Liquidity-hunt reversal at pre-marked levels (contestant plan)
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity hunt, pre-marked levels, reversal
- **Setup:** Mark levels in advance and do nothing in between; wait for price to reach the level.
- **Entry:** If price hunts liquidity below the level, buy; if it hunts liquidity above the level, sell.
- **Stop loss:** Not stated.
- **Target:** Contestant planned to hold a gold sell to 1:4 RR if activated.
- **Filters:** Only trade at own levels ('less is more').
- **Testable:** False — Levels were chart-marked visually and not specified; sweep definition not given.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 3 || Booming Bulls](https://www.youtube.com/watch?v=UjAUyTUgG-I&t=613s) [10:13]

## Absorption (2)
### US-open absorption failure short
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** volume, liquidity heatmap, absorption, trapped buyers, US market open, liquidity
- **Setup:** Bearish view at a marked level/liquidity area. At the US open a green candle prints with very high buyer volume.
- **Entry:** Short only if that green candle fails - i.e. price breaks below its low (the 'blue line'); buyers are then absorbed/trapped. A small position can be taken if a proper red candle forms and price returns into the green candle's area.
- **Stop loss:** Small, just above the body of the candle with slight space (example stop was hunted).
- **Target:** Not specified for gold; levels 3850 zone below.
- **Filters:** Wait if absorption has not happened (buyers winning).
- **Testable:** True — At US open bar(s): if bar is green with volume > k*avg volume, set trigger = bar low; short on close below trigger within N bars; SL above bar body high + buffer; TP next level/2R.
- **Claimed:** Gold example was stopped out.
- **Source:** [Psychology Behind My $1,50,000+ Bitcoin & NASDAQ Trade.](https://www.youtube.com/watch?v=9sfHLfRgnZM) [01:02]-[04:04]

### Delta divergence absorption reversal (long at bottom)
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** volume delta (footprint), absorption, trapped sellers, hammer / long lower wick (LPR candle)
- **Setup:** After a decline, a hammer-like candle with long lower wick (body colour irrelevant) forms with negative delta — sellers made the effort but price closed up (sellers trapped).
- **Entry:** Buy when the next candle is a green body with positive delta (breaks above the divergence candle). Aggressive traders could buy the divergence candle itself, but confirmation gives fewer SLs.
- **Stop loss:** Below the hammer/divergence candle low ('safe stop loss').
- **Target:** Not numerically specified; examples gave large moves.
- **Filters:** Same location filters as the short version.
- **Testable:** False — Needs delta data: div = lower_wick dominant and delta<0 at swing low; trigger next bar close>open and delta>0 (and high>div.high); sl=div.low.
- **Claimed:** None
- **Source:** [How to Use Order Flow in Trading? || Masterclass](https://www.youtube.com/watch?v=ieZ--wMeSxE) [10:10]-[11:11], [14:15]-[17:19]

## Support Break (2)
### Break of low at support, scale-in, fixed 200-point target (NASDAQ)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** support break, scaling in, trailing stop, market structure
- **Setup:** NASDAQ sitting on an important support; sell plan stands unless price moves above the level that would change structure.
- **Entry:** Sell when the low breaks; place first quantity, add second and third only when the trade moves in your favour (or when a counter candle fails).
- **Stop loss:** If it goes against you, cut at a predefined loss (~1,700 in example); SL above structure level; later trailed.
- **Target:** Exactly 200 points from entry.
- **Filters:** None stated.
- **Testable:** True — Short on close below support low; add size at +0.5R and +1R; SL above structure high; TP = entry - 200 pts; trailing stop after +1R.
- **Claimed:** Part of the claimed ~$130,000 day.
- **Source:** [Psychology Behind My $1,50,000+ Bitcoin & NASDAQ Trade.](https://www.youtube.com/watch?v=9sfHLfRgnZM) [05:05]-[08:09]

### N-shape second break of support short (1m)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** support break, N pattern
- **Setup:** Support marked; price rejects from it once, bounces, then returns.
- **Entry:** Sell when price comes back the second time and breaks the support (N-shape).
- **Stop loss:** Not stated; trade nearly reached breakeven before working.
- **Target:** Not stated; ~$6000 profit.
- **Filters:** None
- **Testable:** True — support level S; first touch -> bounce; on second visit if close < S -> short.
- **Claimed:** ~$6000 profit.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=791s) [13:11]

## Ascending Triangle (2)
### Nifty 5m ascending triangle breakout
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** ascending triangle, flat resistance, higher lows, rising trendline, breakout, breakdown
- **Setup:** Price makes repeated highs at roughly the same level (horizontal resistance) while swing lows rise (HL, HL, HL) along an ascending trendline, compressing into the apex.
- **Entry:** Long when a 5m candle closes above the horizontal resistance (7 Sep 2023 example: resistance ~19,636-19,644, entry ~19,650). Drawing also shows the alternative: a break below the rising trendline leads to a downside move.
- **Stop loss:** Below the breakout zone / rising trendline (example stop 28.6 points, 0.15%, at ~19,621).
- **Target:** About 2x risk: example target 60.9 points (0.31%) at ~19,711; Risk/Reward Ratio 2.13 shown on the position tool.
- **Filters:** Intraday NSE session; resistance touched at least 2-3 times with at least 2-3 higher lows in the drawings and examples.
- **Testable:** True — On 5m: find >=2 swing highs within tol% of each other (res = max of them) and >=2 rising swing lows fitted by a line; entry long when close > res; stop = max(trendline value, entry - ~0.15%) or last higher low; target = entry + 2.13*(entry-stop). Mirror: short if close < trendline. Tolerances not given in video.
- **Claimed:** Example trade closed P&L 60.90 points; Zerodha P&L +3,14,022.50 for the 19500 CE position (sold 1800 qty @232.57 and @232.38).
- **Source:** [Triangle Breakout Setup || Technical Setup || Live Trading || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=_kRoHbfzK3I) [00:54]-[06:54]

### Ascending triangle breakout (long)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** ascending triangle, horizontal resistance, rising trendline, higher lows, breakout
- **Setup:** After an up-move, price forms at least two to three highs at roughly the same level (flat resistance) and a series of higher lows that can be joined by a rising trendline, so the range narrows toward the apex.
- **Entry:** Buy when a candle breaks and closes above the horizontal resistance line ('Breakout Entry Activated' arrow on the breakout candle).
- **Stop loss:** Visual only: the red risk zone of the position box ends slightly below the resistance line, near the rising trendline at the breakout point.
- **Target:** Visual only: green target zone roughly twice the height of the red risk zone (about 1:2 RR estimated from the drawn box); price reaches the top and is labelled 'Target hit'.
- **Filters:** 15-minute timeframe shown. No volume or time filters visible.
- **Testable:** True — On 15m bars: find >=2 swing highs within a small tolerance (e.g. 0.2%) defining resistance R, and >=2 rising swing lows fitted by an upward-sloping line; enter long when close > R; stop = just below R (or below trendline value at breakout bar); target = entry + 2 * (entry - stop).
- **Claimed:** None
- **Source:** [Ascending Triangle || Chart Pattern || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=bgr-xRxQuRQ) [00:15-00:24]

## Double Top (2)
### Double top (M-pattern) neckline breakdown short
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** double top, M-pattern, neckline, breakdown candle, resistance
- **Setup:** Price rallies, makes a high, pulls back, then makes a second high at the same level (red horizontal line drawn across both peaks, about 1,337.87). The low of the pullback between the peaks is marked as the green 'Neckline' (about 1,333.26).
- **Entry:** Short when a candle closes below the neckline (red candle box drawn under the neckline after the second peak); position-tool entry about 1,331.97.
- **Stop loss:** Shown variants: just above the breakdown candle (RR about 1.1), above the double-top line at 1,338.44 (RR 0.4), and the final choice about 1,335.00, above the breakdown candle / below the peaks (stop 3.03 pts, 0.23%). Which one is recommended is not stated on screen; the final drawing used 1,335.00.
- **Target:** Final position box target about 1,325.29 (6.68 pts, 0.50%), Risk/Reward 2.2. Rule for choosing target not shown.
- **Filters:** None visible.
- **Testable:** True — Find swing high H1, swing low N, swing high H2 with |H2-H1| <= tol*H1 (tol not given); neckline = N. Short on first 5m close < N after H2; SL = max(high of breakdown candle, mid-level) e.g. a level between neckline and H1; TP = entry - 2.2*risk.
- **Claimed:** None
- **Source:** [Let's learn Chart Patterns! #trading #forex](https://www.youtube.com/watch?v=_ohNDbtfoQA) [00:23]-[01:13]

### Double Top neckline break short
- **Style / TF:** swing · 
- **Indicators / concepts:** double top, neckline, breakout
- **Setup:** Uptrend, first high, pullback to a low (neckline), second high at about the same level as the first.
- **Entry:** Short when price breaks below the neckline (trade box starts at the neckline after the break).
- **Stop loss:** Red box placed just above the neckline (does not extend to the highs).
- **Target:** Green box below the neckline, visibly several times the stop size; exact R:R not labelled.
- **Filters:** None shown.
- **Testable:** True — Find two swing highs within x% of each other with a swing low between; neckline = that low; short on close < neckline; stop = neckline + k*ATR (box size not labelled); target = entry - n*risk.
- **Claimed:** None
- **Source:** [Master the patterns. Control the risk. Let the profits follow.](https://www.youtube.com/watch?v=PKVViULXzvU) [00:03-00:17]

## Support/Resistance Flip (2)
### Fake retest breakout (failed bearish retest -> long)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** support/resistance flip, retest, fake retest / trap, breakout
- **Setup:** A horizontal level (prior swing low/support) is broken to the downside; price then rallies back to retest the level from below (drawn circle at the level) and dips again but makes a higher low instead of continuing down.
- **Entry:** Buy when price reclaims and closes back above the retested level / breaks the small retest high (drawn arrow through the level). Example 8 Sep 2023: entry ~19775 vs level 19764.65.
- **Stop loss:** Below the higher low formed after the fake retest; example stop 30.95-32.40 pts (0.16%) at ~19743-19745.
- **Target:** Fixed RR position box ~1:1.5 (target 48.65 pts, 0.25%; RR shown 1.5 and 1.57).
- **Filters:** NIFTY index 5m chart; trade executed via weekly ATM call option (19750 CE).
- **Testable:** True — level = prior swing low; flag break: close < level; retest: high >= level after break and close < level; then higher low forms; long when close > level and close > retest_high; SL = recent higher low; TP = entry + 1.5*(entry-SL).
- **Claimed:** Single live trade: NIFTY 14 Sep 19750 CE total P/L +1,67,355 (Zerodha positions screen).
- **Source:** [Fake Retest Breakout || Technical Setup || Live Trading || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=a2mPpV6qK_4) [00:46]-[04:31]

### Retest of broken horizontal level - long/short with two targets
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** EMA 200, support/resistance flip, breakout retest, previous day low (PDL)
- **Setup:** A grey horizontal band marks a key level (prior swing high/low or PDL). Price breaks it (gap or impulse).
- **Entry:** Enter when price returns to the band and holds (long above broken resistance on M&M; short below PDL retest on Nifty 23 July; Nifty 20 July long at band near EMA 200 which went to stop).
- **Stop loss:** Beyond the opposite side of the grey band (red box).
- **Target:** Target 1 and Target 2 labels (roughly 1:1 and 1:2 of risk).
- **Filters:** Nifty 50 index and Mahindra & Mahindra on NSE 5m; EMA 200 visible on Nifty chart.
- **Testable:** True — level = prior day low/high or swing pivot; if close crosses level then later bar low touches level and close stays above (long) -> entry; SL = level - band_width; TP1 = entry + R, TP2 = entry + 2R.
- **Claimed:** Nifty 20 July long appears stopped out (price dropped below red box); others shown as targets hit.
- **Source:** [Best Trading Setups of This Week || Trade Logic Series](https://www.youtube.com/watch?v=mn4Ojw5Tno8) [01:12]-[01:23], [04:25]-[04:45], [05:39]-[05:49], [06:24]-[06:44]

## Multi-Timeframe Analysis (2)
### Multi-timeframe plan: analyse higher TF, execute lower TF
- **Style / TF:** intraday · 1h, 15m, 4h
- **Indicators / concepts:** multi-timeframe analysis, trend identification
- **Setup:** Intraday: identify trend/structure on 1H. Swing: identify on 4H.
- **Entry:** Intraday execution on 15m (on-screen text '1Hour- Analysis', '15 Mins- Execute'). Swing execution TF not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Trade in the direction of the higher-timeframe trend (implied by 'Up TREND / Down Trend' heading above the plan; not explicitly stated).
- **Testable:** True — Compute 1H swing structure (HH/HL = up, LH/LL = down); only allow 15m long entries when 1H is up and short when 1H is down. Entry trigger itself not specified.
- **Claimed:** None
- **Source:** [Day 50: Uptrend, Downtrend And Sideways Market Explained](https://www.youtube.com/watch?v=apx3r6rRjvI) [00:08-00:34]

### Top-down support-retest long on gold with tight 1m stop
- **Style / TF:** scalping · 4h, 15m, 1m
- **Indicators / concepts:** multi-timeframe analysis, support retest, horizontal levels, tight stop / high risk-reward, adding to a winner at the next level
- **Setup:** 4h chart in an up-move near recent highs; 15m shows a rally then pullback; on 1m price sells off into a marked horizontal level (yellow line about 4,487-4,488, with a red line about 4,480 below).
- **Entry:** Long placed on the 1m chart at the horizontal level after the pullback low (position tool entry about 4,487.5-4,488). A second buy appears at about 4,492.4, the line labelled 'support' (likely added once price reclaimed that level). Exact trigger candle is not identifiable from frames.
- **Stop loss:** Just below the 1m swing low: final tool shows stop 2.45 points (0.055%) below entry; initial tool placement showed a wider stop about 7.7 points (0.17%) near the red line.
- **Target:** About 19.3 points (0.429%) above entry, near 4,506-4,507, just beyond the 4,500 level line; risk/reward shown 7.87. Phone shows positions marked at about 4,505.15.
- **Filters:** Evening session about 20:20-20:55 IST (UTC+5:30 clock); higher timeframes checked first.
- **Testable:** False — Support/level lines are hand-drawn and the entry trigger is spoken, not shown. Rough idea only: if 4h trend up and 1m low tags a prior 15m support level then closes back above it -> buy; sl = swing low - buffer; tp = next round level (4,500) + buffer; add on reclaim of intermediate level.
- **Claimed:** Overlay '$27,000+ booked live on YouTube'; phone shows floating profit about 30,280 USD (17,530 + 12,750) on two XAUUSD buys; tool R:R 7.87.
- **Source:** [Trading profits backed by Learning and Analysis #trading](https://www.youtube.com/watch?v=dkGIimXQTYM) [00:07]-[00:31]

## Sideways Market (2)
### Range box: buy at bottom, buy breakout above top
- **Style / TF:** intraday · 
- **Indicators / concepts:** sideways market, range, support, breakout
- **Setup:** Price oscillating in a box with multiple touches at top and bottom.
- **Entry:** Buy at the box bottom (caption 'yahan pe buy maaro', 'Buy'); also buy when price breaks above the box top (arrow drawn above box, caption 'Buy').
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None visible.
- **Testable:** True — Range = rolling highest high / lowest low over N bars with low width; buy when low touches range bottom then bullish close; or buy when close > range top. Stops/targets must be assumed.
- **Claimed:** None
- **Source:** [Day 50: Uptrend, Downtrend And Sideways Market Explained](https://www.youtube.com/watch?v=apx3r6rRjvI) [01:15-01:27]

### Range box: buy bottom, sell top
- **Style / TF:** intraday · 
- **Indicators / concepts:** sideways market, support, resistance, range
- **Setup:** Sideways box defined by 1 and 3 at the top and 2 and 4 at the bottom (caption 'market ek box').
- **Entry:** Buy at later touches of the box bottom (green candles drawn; caption 'Yahan pe buy karo'); sell at the box top touch (red candle drawn; caption 'Yahan pe mujhe hi sell karna').
- **Stop loss:** Not shown.
- **Target:** Not shown (presumably the opposite side of the box, not stated).
- **Filters:** Box needs at least two touches on each side before trading it.
- **Testable:** True — Define range from two swing highs (top) and two swing lows (bottom) within tolerance; buy on a bullish candle at the bottom, sell on a bearish candle at the top; targets/stops must be assumed.
- **Claimed:** None
- **Source:** [Day 51: Rejection Candle Vs Power Candle In Breakouts 📊](https://www.youtube.com/watch?v=mlrWUBI_Bp8) [00:44-01:01]

## Time-Window Range (2)
### Gold 11:30-12:30 range Fibonacci entry levels
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** Fibonacci retracement/extension, time-window range, fib extension breakout, session high/low
- **Setup:** On Gold (XAUUSD) intraday, mark the HIGH and LOW of the price range formed between 11:30 and 12:30 (session time, likely IST). Apply the Fibonacci tool across that high-low range.
- **Entry:** Two projected levels from the fib: 'Bearish Entry Level' at fib -1 (above the range) = sell trigger; 'Bullish Entry Level' at fib 2 (below the range) = buy trigger. Example executed a SELL when price reached the upper (-1) level.
- **Stop loss:** Not stated numerically; drawn only as a zone above the sell entry on the chart.
- **Target:** Not stated numerically; shown as a lower zone ('TARGET HIT'); app feed mentions multiple targets ('First Target', '2nd Target'). Exact RR not given.
- **Filters:** Time filter: range is defined strictly by the 11:30-12:30 window; levels are only valid once that window closes.
- **Testable:** True — window = bars with time in [11:30,12:30]; H=max(high), L=low=min(low), R=H-L; with fib drawn 0=H,1=L: bearish_level = H + R (fib -1), bullish_level = L - R (fib 2). After 12:30, SELL when price touches bearish_level, BUY when price touches bullish_level. Target/stop undefined by OHLCV alone -> would need assumed RR; backtest with e.g. stop = 0.5R, targets at intermediate fib levels.
- **Claimed:** Implied wins via app posts 'Hope we made money together', 'First/2nd Target Hit'; no win-rate or verified stats shown.
- **Source:** [Gold #trading](https://www.youtube.com/watch?v=BIH0cG948gg&t=35s) [00:35]

### 11:30-12:30 Fib range trap-reversal (giveaway winner)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fibonacci (levels 2, 1.62, 1.27, 1, 0.5, 0, -0.62, -1), LuxAlgo Sessions, time-window range, Tokyo-London session overlap, trap (false break), reversal
- **Setup:** Draw the 'special Fib tool' from the high to the low of the 11:30 AM-12:30 PM range; watch the Tokyo-London overlap that follows.
- **Entry:** On-screen rule ends with 'TRAP - REVERSAL': schematic shows price pushing beyond the Fib range extreme (trap) and then reversing; trade is entered in the reversal direction. Gold examples show longs at the range low area after a dip and shorts near highs after a push up. Exact trigger candle/level not stated.
- **Stop loss:** Red stop zone beyond the trap extreme in the examples; exact rule not readable.
- **Target:** Teal target zone; chart named 'BTC FINAL 1:3' suggests 1:3 risk-reward, and gold example boxes carry risk/reward labels (values not legible).
- **Filters:** Time window 11:30 AM-12:30 PM for the range; trade during the Tokyo-London overlap (sessions shown as Tokyo 0000-0900, London 0700-1600 in the indicator legend, timezone of settings not confirmed).
- **Testable:** True — rng_hi/rng_lo = high/low of 5m bars 11:30-12:30; fib(k) = rng_lo + k*(rng_hi-rng_lo) for k in [-1,-0.62,0,0.5,1,1.27,1.62,2]. After 12:30 during overlap window: if low < rng_lo (or < fib(-0.62)) and a later close back > rng_lo -> long, SL = trap low, TP = entry + 3*risk; mirror for shorts above rng_hi. Trap depth and confirmation are assumptions to tune, not stated.
- **Claimed:** None
- **Source:** [Giveaway Winner Trading Strategy Revealed! #trading](https://www.youtube.com/watch?v=EmTO1owrs5E) [00:12]-[01:38]

## Stop Hunt (2)
### Liquidity sweep of obvious previous high + reversal
- **Style / TF:** intraday · 
- **Indicators / concepts:** Volume, stop hunt, liquidity pool, liquidity sweep, smart money, previous high, reversal, false breakout, market structure
- **Setup:** Uptrend makes an obvious previous high, then price consolidates below it; short sellers' stop losses cluster just above that high (liquidity pool). Smart money needs this liquidity to enter or exit large positions.
- **Entry:** Not stated explicitly. Spoken: price goes above the obvious high, stops trigger, buy orders activate and the market gets liquidity; if price then immediately comes back down, you may get a liquidity sweep + reversal. Graphic shows one candle wicking above the previous high ('Sweep') and closing back below it, with a red down arrow labelled 'Reversal'. Implied: treat a quick return below the swept high as a reversal signal rather than buying the breakout.
- **Stop loss:** Not stated or shown.
- **Target:** Not stated; the red arrow points down below the consolidation range under the high.
- **Filters:** Check context before acting: market structure (HH/HL), volume, session and news. Do not take an immediate breakout entry on an obvious high without asking whether it is a real breakout or liquidity collection.
- **Testable:** True — prev_high = confirmed swing high (pivot) that has stood for >= k bars with price consolidating below it. Signal short when high[t] > prev_high and close[t] < prev_high (wick above, close back below). Entry next open; stop/target must be chosen by tester (not given). Context filters (session/news) need extra data.
- **Claimed:** None
- **Source:** [Gold Stop Hunt Explained 🔥 | Liquidity Sweep & Smart Money Concepts](https://www.youtube.com/watch?v=BxWVG9qlG94) [00:24]-[00:37]

### Stop-hunt below consolidation then rally (retailer trap illustration)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (lengths not shown), stop hunt, consolidation, trend continuation, risk-reward box
- **Setup:** Strong 1m uptrend in BankNifty futures, price above both moving averages; option forms a small sideways base after an impulsive move.
- **Entry:** Long call around the consolidation (shown on the 46800 CE ~09:59-10:00).
- **Stop loss:** Just below the consolidation low; shown as Stop ~15.40 points (~3.7%) on the option, which was hit.
- **Target:** Target box ~93-96 points above entry (~23%); risk/reward label around 5-6; price later reached the target area after the stop-out.
- **Filters:** Morning session; trend direction from futures chart.
- **Testable:** False — Shown as a lesson about tight stops being swept, not a rule set; no explicit trigger to code.
- **Claimed:** Positions screen total about ₹24,168 for the day (unverified).
- **Source:** [Retailers trap 🪤 #trading #stockmarket #sharemarket #banknifty #nifty50 #nifty #intradaytrading](https://www.youtube.com/watch?v=ukGI37IiAAM) [00:00]-[00:57]

## Range / Consolidation (2)
### Consolidation box breakout (both directions) on EUR/USD 5m
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** rectangle (range box), TradingView long/short position tool, horizontal dashed line, range / consolidation, range breakout, breakdown, previous day low as reference level, fixed RR bracket
- **Setup:** Price moves sideways for several hours, forming a clear range that is boxed from the highest high to the lowest low of the consolidation (first box about 09:00-13:20 IST, second box about 14:40-19:30 IST on 20 Mar 2024).
- **Entry:** Short when a strong candle breaks and closes below the box bottom; long when a strong candle breaks and closes above the box top. The position tool is placed at the close of the breakout candle.
- **Stop loss:** Short: about 9.8 pips (0.00098, 0.09%) above entry, inside the box. Long: about 4.3-4.8 pips (0.00043-0.00048, 0.04%) below entry, inside the upper part of the box. Exact placement rule not stated on screen.
- **Target:** Fixed RR bracket: short trade shows RR 2.45 then 2.27 (closed P&L 0.00218); long trade shows target 0.00122 (12.2 pips) with RR 2.54, and an alternative long drawing with RR 1.65-1.82. The short trade's move ended near the dashed line from the previous day's low (about 1.0837).
- **Filters:** Not visible. The first range formed after an up move; the second range formed at the previous-day-low dashed level after the selloff.
- **Testable:** True — On 5m bars: range_hi = max(high, N), range_lo = min(low, N) over the last N bars (e.g. N = 24-50); require (range_hi - range_lo) small relative to ATR. If close < range_lo -> short, SL = entry + k*ATR (or about 10 pips), TP = entry - 2.5*SL distance. If close > range_hi -> long, SL = entry - k*ATR (about 5 pips), TP = entry + 2.5*SL distance. N, range width threshold and SL size are not given and must be tuned.
- **Claimed:** End card promotes the full video as 'High Win Rate'; no numbers given.
- **Source:** [Best Forex Setups! || Watch Full video on the Channel!](https://www.youtube.com/watch?v=C2fAFx8t388) [00:00]-[00:56]

### Descending trendline + flat support breakdown -> buy ATM put
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (type/period not shown), descending trendline, range / consolidation, descending triangle, support breakdown, lower highs
- **Setup:** After a strong move, price forms a horizontal range; mark range high zone and range low zone; draw a descending trendline across lower highs so price is squeezed toward the range low; price trades below the moving averages near the range low.
- **Entry:** Buy ATM put at market as price presses into/through the range-low zone; add more on the breakdown candle (position grew from 5,400 to 10,800 qty).
- **Stop loss:** Not shown on screen.
- **Target:** Not shown; position partly exited after the option rose ~35 -> ~47.7 (spot fall of ~16-17 points below support).
- **Filters:** Price below both moving averages; lower highs under a descending trendline.
- **Testable:** True — range_high = max(high[-N:]), range_low = min(low[-N:]) with (range_high-range_low) small vs ATR; lower highs: linear fit of swing highs has negative slope; close < EMA_fast and close < EMA_slow; short when close < range_low; stop above last lower high / trendline (assumed, not shown); target e.g. range height projected down.
- **Claimed:** On-screen open P&L: +8,953, +17,863, +23,852, +53,012, then +75,763.75 with 5,400 qty remaining. Title claims 'perfect breakout'.
- **Source:** [Perfect breakout trade#banknifty #finnifty #nifty #sharemarket](https://www.youtube.com/watch?v=JkwJlm48YfU) [00:01]-[00:58]

## Consolidation Box (2)
### Range breakout trade logged in backtest sheet (rules not shown)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** two moving-average lines (type/length not shown), consolidation box, breakout, backtesting journal
- **Setup:** Visible example: price consolidates sideways in a box (pink rectangle) below/around two moving-average lines.
- **Entry:** Long position tool placed at the candle that breaks above the box; exact trigger not stated on screen.
- **Stop loss:** Red risk zone below entry; sheet records stop distance as SL % (values roughly 0.22-0.73%). Placement rule not shown.
- **Target:** Green reward zone above entry, taller than the stop zone; exact RR not readable. Outcomes logged as TARGET, SL, BE (breakeven) or TRAILING.
- **Filters:** Sheet logs time of trade (e.g. 12:00-20:30) and a 'High Break (YES/NO)' flag and 'Move %' per day; their role as filters is not explained without audio.
- **Testable:** False — Box definition, entry trigger and target multiple are not specified on screen; could be approximated as N-bar range breakout on 5m with stop as % of price, but that would be guesswork.
- **Claimed:** None
- **Source:** [How to do Backtesting #trading](https://www.youtube.com/watch?v=cF5iRH-j1Vk) [00:12]-[00:38]

### Tight consolidation range breakout (swing, stock futures)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** moving average (unlabelled curved line on chart), consolidation box, range breakout, futures rollover
- **Setup:** Stock moves sideways in a narrow range for about 2 months (box drawn around highs and lows of the range). In the Hero MotoCorp example the range forms after a prior downtrend and a rally.
- **Entry:** Buy when a strong candle breaks out above the top of the consolidation box (long position box starts at the breakout candle).
- **Stop loss:** Below the consolidation box (red SL zone extends from entry to just under the range low).
- **Target:** Two targets marked above (Target 1, Target 2); final target reached was a 12%+ move. Exact target calculation not shown.
- **Filters:** Not shown. Position was held across expiry by rolling July futures to August futures.
- **Testable:** True — Daily bars: range_high = max(high, 40), range_low = min(low, 40); require (range_high - range_low)/close < X% (tight range, threshold unknown). Entry long when close > range_high. SL = range_low. Exit at +12% or two fixed targets (target logic unknown). Tightness threshold, lookback length and target rule are assumptions.
- **Claimed:** Hero MotoCorp: final target hit, 12%+ move; Telegram recap: deployed capital ~1,10,000, booked profit 87,960, ROI 77% in a single trade (futures leverage), had to roll over once.
- **Source:** [Swing Trading](https://www.youtube.com/watch?v=t5hBnJHzrwQ) [00:00-00:43]

## Previous Day Low (2)
### Previous-day-low zone bounce long
- **Style / TF:** intraday · intraday (exact TF not shown; time axis 19:00-20:00 in 15-min labels)
- **Indicators / concepts:** previous day low, support zone, candle confirmation, risk-reward position tool
- **Setup:** Price had spiked up then consolidated and dropped back into a grey zone drawn at the previous day's low (caption 'Ke Previous Day Low Pe ... High Chance Hai Ki ... Jaayega').
- **Entry:** Wait for the candle at the zone to convert/form a bullish candle ('Agar ye candle ... convert hoti hai / banti hai, to hum yahan pe enter karenge'); on-screen, entry is taken after a strong green candle closes back up out of the zone.
- **Stop loss:** Just below the zone / recent low; on screen stop 3.855 (0.09%), risk amount 750, later shown as 2.267 (0.05%) with qty 110.
- **Target:** Long position tool target near the upper (prior high/pink) line; RR shown 3.93, later 6.69. Trade booked at profit (~+9,620 USD peak shown, booked around +4,800 to +9,600).
- **Filters:** None stated visually.
- **Testable:** True — pdl = prev_day.low; zone = [pdl - k*ATR, pdl + k*ATR]. If intraday low enters zone and a bullish candle closes above zone top (close>open and close>zone_high): long at close; SL = min(low of zone touch) - buffer; TP = entry + 4*(entry-SL) or prior intraday swing high.
- **Claimed:** Single live trade shown in profit (+3,850 rising to +9,620 USD on screen).
- **Source:** [Booked Live On YouTube ✅📈](https://www.youtube.com/watch?v=cN8pCf4w9Fs) [00:05]-[00:42]

### NIFTY failed-first-breakout, buy the pullback (previous day low context)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** previous day low, failed breakout, pullback
- **Setup:** Around previous day low; speaker observes the first breakout attempt usually fails.
- **Entry:** Buy on the pullback after the first failed breakout.
- **Stop loss:** About 20 points.
- **Target:** About 43 points; booked at target (holding for more would have failed).
- **Filters:** None stated.
- **Testable:** True — After price breaks above a swing high and falls back, buy on the subsequent pullback low holding above PDL; SL 20 pts; TP 43 pts.
- **Claimed:** None
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc) [09:08]-[10:09]

## Trendline Support (2)
### Rising trendline / parallel channel support buy
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** trend line, parallel channel, trendline support, higher lows, uptrend
- **Setup:** Price is making higher lows in an uptrend; a trendline is drawn connecting the lows (a thick parallel channel can be used instead).
- **Entry:** When price comes back to the trendline and takes support there, buy (captions 'price yahan aake isko support lega to hum yahan pe buy karenge').
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — fit line through last 2-3 swing lows (ascending); long when low touches line within tolerance and close > line; tolerance, stop and target undefined
- **Claimed:** None
- **Source:** [Learn The Tools That Real Traders Actually Use 📈](https://www.youtube.com/watch?v=Dturyxk-2mw) [00:39]-[00:57]

### Call buy on trendline/EMA pullback with tight option stop
- **Style / TF:** scalping · 
- **Indicators / concepts:** EMA (two, lengths not labelled), trendline support, horizontal level, trap / shakeout, high risk-reward
- **Setup:** Spot in uptrend above rising trendline and EMAs, testing a horizontal level (~51265) after a red pullback candle.
- **Entry:** Call option bought around 177 as spot recovers back to the level (exact trigger not stated).
- **Stop loss:** Position tool stop 172.50, i.e. 4.20 points (2.38%) below the ~176.70 entry on the option; a separate blue line at 157.90 is also visible on the option chart.
- **Target:** Open-ended; tool shows RR 9.73 while open and 'Closed P&L 44.55, RR 10.61' at exit near 221.
- **Filters:** Title says 'trap market' (choppy two-sided move) - meaning not explained without audio.
- **Testable:** False — Entry trigger is visual and on option premium; trendline/level hand-drawn. Could approximate: spot close>EMA and pullback to EMA, buy ATM call, SL = entry-2.4% premium, trail - but stop/target rules are not stated.
- **Claimed:** Trade closed at RR 10.61 (Closed P&L 44.55 points x 900); day total ₹43,827.50 including a -9,270.75 loss.
- **Source:** [Banknifty option scalping #banknifty](https://www.youtube.com/watch?v=cx5iD-WYVsM) [00:01]-[00:57]

## Daily Bias (2)
### Top-down daily bias (HTF bias -> LTF entry)
- **Style / TF:** intraday · 1d, 15m, 5m
- **Indicators / concepts:** daily bias, higher timeframe / lower timeframe alignment, multi-timeframe top-down, directional bias, level reclaim / break, pullback entry
- **Setup:** Step 1 (HTF = Daily): read the daily candle / structure to set a directional bias for the day. A bullish daily candle (e.g. forming up after a pullback / reclaiming a level) = long-only bias; a bearish daily candle = short-only bias.
- **Entry:** Step 2 (LTF): switch to a lower timeframe and enter only in the direction of the daily bias; drawing shows price breaking/reclaiming a small horizontal level, pulling back, then continuing, with the entry taken on that continuation in the bias direction.
- **Stop loss:** Not stated explicitly in this clip (framework/concept video).
- **Target:** Not stated explicitly; drawing shows riding the continuation move (arrow up) in the bias direction.
- **Filters:** Only trade LTF setups that agree with the HTF (daily) bias; skip counter-bias setups.
- **Testable:** True — daily_bias = sign(daily_close - daily_open) or bullish/bearish daily candle vs prior level; on LTF, if daily_bias bullish: long on break-and-retest of a recent LTF resistance; if bearish: short on break of LTF support. Bias definition is the codeable part; exact 'level reclaim' trigger is discretionary and must be approximated.
- **Claimed:** None
- **Source:** [What is Daily Bias? #trading](https://www.youtube.com/watch?v=EDXIy6YMmJ4) [00:13]-[01:28]

### Daily-bias + demand-zone retest (crude oil)
- **Style / TF:** intraday · 1d, 5m
- **Indicators / concepts:** daily bias, directional bias, demand zone / support zone, Morning Star reversal, retest entry, risk:reward trailing
- **Setup:** On the daily chart determine bias: a bullish reversal (e.g. Morning Star at a swing low) sets a long-only bias for the day. Mark the demand/support zone created at the reversal swing low.
- **Entry:** Drop to 5m; when price pulls back into the marked demand zone, enter long in the direction of the bullish daily bias (shown via TradingView long-position tool).
- **Stop loss:** Just below the demand zone (shown ~0.77% / 0.88 pts below entry).
- **Target:** Trail the target upward with the move; shown R:R grew from ~1.54 to 2.51 to 3.04 (target ~2.35% vs stop ~0.77%).
- **Filters:** Only take trades aligned with the daily bias; no counter-bias trades.
- **Testable:** True — bias_bull = daily morning-star / bullish reversal at swing low; zone = [low, close] of reversal candle on 5m; if bias_bull and price re-enters zone: long; SL = zone_low - buffer; TP = entry + k*(entry-SL) with k trailed. Morning Star and 'demand zone' are the subjective parts; approximate morning star with 3-candle pattern and zone with recent swing low.
- **Claimed:** On-screen replay showed a winning long with risk:reward up to 3.04 (illustrative, single example).
- **Source:** [Why Daily Bias Matters! #trading](https://www.youtube.com/watch?v=n415few1bFI) [00:01]-[01:03]

## Range (2)
### Range breakout-retest long on gold (visual)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** range, breakout, retest, liquidity sweep, risk/reward box
- **Setup:** Price was in a range ('Is range mein tha'); price broke out above a horizontal level and came back to retest it.
- **Entry:** Long view after breakout + retest; buy order placed at a drawn line ('Agar is line ke ... hamara buy ho jayega'); quantity sized at that level.
- **Stop loss:** Below the retest/range area (red box under entry); exact level not stated.
- **Target:** Upper drawn target; position boxes show RR 5.14 (closed P&L 11.442, target 11,442) and RR 12.12 (target 16.473, 0.40%).
- **Filters:** None stated; captions mention a sweep happening before the move.
- **Testable:** False — Levels and range boundaries are hand-drawn; an approximation would be: define N-bar range high, wait for close above it, enter long on pullback touching the range high, stop below retest low, target multiple R. Parameters not given in video.
- **Claimed:** Overlay claims $60,000+ booked live on YouTube; P&L counter shown up to +57,006.50 on one position and +28,726.50 / +44,606.50 on others.
- **Source:** [Booked $60,000 Live on YouTube ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=Fl9BU04vRBc) [00:07]-[00:21]

### Range: sweep of range high then move to range low
- **Style / TF:** swing · 1d
- **Indicators / concepts:** range, liquidity above highs, liquidity below lows, sweep
- **Setup:** Price forms a range between a marked high line and low line after a rally (BTC daily, Apr 2026).
- **Entry:** Not shown; only a hand-drawn path is sketched.
- **Stop loss:** Not shown.
- **Target:** Sketch moves from above the range high down to the range low line.
- **Filters:** None visible.
- **Testable:** False — No entry or stop shown. Could be studied as: after price trades above a range high and closes back inside, measure probability of reaching the range low.
- **Claimed:** None
- **Source:** [The Simplest Way To Learn Liquidity😮](https://www.youtube.com/watch?v=Zwn-sQh2HlQ&t=29s) [00:29]

## Trailing Stop (2)
### Step trailing of stop into profit on a gold short
- **Style / TF:** intraday · 
- **Indicators / concepts:** trailing stop, lock in profit, move stop below entry
- **Setup:** An open short on XAU/USD that has moved in favour (entry 4,483.504, price around 4,472-4,475).
- **Entry:** Not shown in the clip (position already open since May 20, 7:27 PM).
- **Stop loss:** Stop moved from above entry to below entry: first to ~4,478.4 (locks ~+$748), then to 4,474.307 (locks ~+$1,352) as price kept falling.
- **Target:** TP at 4,469.47 (+$2,063) later moved to 4,468.38 (+$2,223); position closed around +$2,060.
- **Filters:** None shown.
- **Testable:** False — Exact trailing distance/trigger is not stated on screen; a generic version would be: for a short, after price moves X in favour, set stop = entry - k*X stepwise. Parameters unknown, so not testable as shown.
- **Claimed:** Single trade floating/closed P/L about +$1,830 to +$2,060 on 1.47 lots; account balance about $121-123k.
- **Source:** [Trailing is also an important trading skill ✅ #trading #gold](https://www.youtube.com/watch?v=gvbsphIz_fw) [00:07]-[00:56]

### Trail stop at 1:3 reward-to-risk
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** trailing stop, risk-reward 1:3
- **Setup:** An open trade (example: BTC short) moving in favour.
- **Entry:** Not shown.
- **Stop loss:** Initial stop not legible; stop is trailed per 'Trailing 1:3' caption.
- **Target:** Trade allowed to run with a trailed stop; exact trailing mechanics not visible (interpreted as start trailing / lock in once 3R reached).
- **Filters:** None shown.
- **Testable:** False — Exact rule not stated; one reading: when unrealized profit >= 3R, move stop to lock profit and trail by swing points. Needs audio to confirm.
- **Claimed:** Positions shown at about +1,104 and +2,226 USD.
- **Source:** [Learn how to Trail #trading](https://www.youtube.com/watch?v=oJ87nNXRKTY) [00:00]-[00:12]

## Hammer (2)
### Hammer at end of downtrend
- **Style / TF:** swing · 
- **Indicators / concepts:** Hammer, candlestick pattern, long lower shadow, bullish reversal, downtrend
- **Setup:** Must form at the end of a downtrend (caption). Downtrend not defined.
- **Entry:** Not shown. Candle drawn: small body at the top, long lower wick (about 2x the body height in the drawing), no upper wick.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Prior downtrend only.
- **Testable:** True — body = abs(close - open); lower = min(open, close) - low; upper = high - max(open, close); hammer = lower >= k1*body and upper <= k2*body (k1 about 2 from drawing, k2 small; neither stated); signal_long = hammer and downtrend (definition undefined)
- **Claimed:** None
- **Source:** [Hammer Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=HBxbNT54F9Y) [00:02]-[00:13]

### Hammer (long lower wick) reversal candle
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** hammer, reversal candle, long lower wick, rejection of lows
- **Setup:** A candle whose open is near the top, price falls far during the candle, then recovers and closes near the high, leaving a small (green) body at the top and a long lower wick.
- **Entry:** Not shown; the candle is labelled 'REVERSAL' and 'BU...' (likely bullish).
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown. The example is drawn after an up move on the Nifty chart, but whether prior trend matters is not stated on screen.
- **Testable:** True — Candle detection only: lower_wick = min(O,C) - L; body = |C-O|; hammer if lower_wick >= k*body and (H - max(O,C)) small and C near H. k not given. Entry/exit rules need audio.
- **Claimed:** None
- **Source:** [What is a Hammer or Reversal Candle?](https://www.youtube.com/watch?v=YlA505Rgr58) [00:02]-[01:02]

## Area Of Interest (Aoi) (2)
### Gold higher-timeframe AOI rejection + 5m day-high trap short (illustrative only)
- **Style / TF:** intraday · 5m, 1h
- **Indicators / concepts:** area of interest (AOI), higher-timeframe rejection, day-high trap, bearish confirmation
- **Setup:** Price reaches a higher-timeframe Area of Interest and is rejected; a 'day high trap' forms on the 5-minute chart.
- **Entry:** Short on a 'strong bearish confirmation' after the day-high trap on 5m (confirmation candle not precisely defined).
- **Stop loss:** not stated
- **Target:** not stated (claimed outcome 100++ / 280++ pips down)
- **Filters:** none stated
- **Testable:** False — Not codeable as shown: 'Area of Interest', 'day high trap' and 'strong bearish confirmation' are discretionary/visual and are not defined with price rules or levels.
- **Claimed:** '100++ Pips Down from our Entry', '280++ Pips down', live P&L shown approximately +$5,776 total
- **Source:** [#trading on Tuesday!!](https://www.youtube.com/watch?v=HL_AohgQFZI) [00:07]-[00:17]

### Third-touch AOI level fade
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** area of interest (AOI), horizontal level, multiple touches, resistance, rejection candle
- **Setup:** Mark a thin horizontal AOI where price has reacted at least twice (touches numbered 1 and 2). Wide boxes that do not fit the reactions are rejected; the level should fit the turning points cleanly.
- **Entry:** When price returns to the level a third time, take the trade directly at the level ('teesre pe to seedhe'); in the stock example a short is drawn at a candle reaching the level, with captions about a good candle/body ('ke liye body hai', 'achha candle hai'). Caption 'theek hai to 4th trade hi karunga' suggests a 4th touch is also traded.
- **Stop loss:** Just beyond the level: sketch shows stop 2.25 (0.663%); TMPV example stop 1.10 (0.317%) above the level; an earlier attempt used stop 1.80 (0.519%).
- **Target:** Position-tool targets shown: sketch 4.90 (1.423%), RR 2.18; TMPV example RR adjusted 1 -> 1.64 -> 2.41 -> 4 (target 4.40, 1.269%), price reaching it ('bada move aaya', 'ho gaya').
- **Filters:** Combine the AOI with your other knowledge/confirmation ('combine karo apni ... knowledge ke saath'); exact confirmation not defined.
- **Testable:** True — On 5m bars: find swing highs (fractal, k bars); cluster swing highs within tol% into a level; if cluster count >= 2 and current high touches level +/- tol and close < level -> short; SL = level + s% (about 0.3-0.65%); TP = entry - R*risk with R in 2-4 (k, tol, s not stated). Mirror for supports.
- **Claimed:** Example trade shown reaching RR 4 target on TMPV (single cherry-picked example).
- **Source:** [Day 66: Area Of Interest Explained](https://www.youtube.com/watch?v=lhRNne1m25w) [00:21]-[01:09]

## Breakout Candle (2)
### NIFTY double-bottom sweep after breakout pullback
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout candle, pullback, double bottom sweep
- **Setup:** Strong breakout candle, then pullback to a level; price takes support with a sweep of a double bottom.
- **Entry:** Buy if a candle body breaks upward from the base.
- **Stop loss:** About 40 points.
- **Target:** 60-65 points (about 1:1.5); target 1 then target 2 at a marked zone.
- **Filters:** None
- **Testable:** False — Levels and structure are chart-visual only; approx: after breakout, pullback sweep of equal lows then body close above prior candle high -> long, SL 40, TP 60.
- **Claimed:** None
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=549s) [09:09]

### Stop below body of large breakout candle (replay round)
- **Style / TF:** intraday · 
- **Indicators / concepts:** breakout candle, stop placement, trap avoidance, cost-to-cost (breakeven)
- **Setup:** A large candle breaks all prior small candles and the high; the candle low would make the stop too large.
- **Entry:** Buy already given by host (pre-set replay entry).
- **Stop loss:** Around the half of the breakout candle, slightly below; mark the candle body (not the wick) and place stop just below the body. Exactly at the half is said to risk a trap.
- **Target:** First 1:2; after reaching 2R move stop to cost (breakeven); contestant exited at ~1:2-2.5 because the candle was very volatile.
- **Filters:** None
- **Testable:** True — if breakout_candle (close > max(high[-n:-1]) and range > k*avg_range): entry=close; sl=min(open,close) - small_buffer (or below 50% of candle); tp=entry+2*(entry-sl); on 2R hit move sl to entry
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 2 || Booming Bulls](https://www.youtube.com/watch?v=TiAKZTYq0dY&t=1348s) [22:28]

## Pullback (2)
### NIFTY 5m pullback to 50/200 EMA after super-bullish candle
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** EMA 50, EMA 200, pullback, moving average retest, small range market
- **Setup:** Bias bullish; slow/low-range market on 15m. Price retests the moving average (speaker uses only 50 and 200 EMA on 5m for support and trailing) and the first candle there is super bullish.
- **Entry:** Do not chase; wait for a pullback after the bullish candle, then buy as price moves back up.
- **Stop loss:** Small: about 14 NIFTY points (option premium points) in the example.
- **Target:** About 35 points (RR ~1:2.5); exit quickly - small targets because holding options to target is difficult.
- **Filters:** Low-volatility period: reduced capital, small SL/targets. Plan to widen targets/stops and quantity when range expands.
- **Testable:** True — 5m: if low touches EMA50 (or EMA200) and that bar is a large bullish candle (close near high, body > 0.6 range), wait for a pullback bar, then buy on break of the bullish bar's high; SL 14 pts / TP 35 pts (or scale to ATR).
- **Claimed:** Speaker says this NIFTY approach hit more targets than stops over two weeks (one SL that week).
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc) [07:06]-[08:08]

### Pullback-low re-entry long inside impulse
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** pullback, internal low, continuation
- **Setup:** After the impulse up from the lows, price makes a pullback; a yellow line is drawn at the pullback low (~22:04).
- **Entry:** Long at/near the pullback-low line when price returns to it.
- **Stop loss:** Just below the pullback line (stops shown 1.73-2.17 points).
- **Target:** The prior high / top of the move.
- **Filters:** None visible.
- **Testable:** True — After a swing-low-to-swing-high impulse, mark the first higher low; on retest of that low enter long, SL = low - ~2 pts (gold), TP = impulse high. Pivot lengths not shown.
- **Claimed:** Boxes show RR 4.82, 2.23, 4.78 for variants; one shows Closed P&L -1.73 (stopped).
- **Source:** [Master Liquidity Easy Way](https://www.youtube.com/watch?v=sOTpWhWCVr4&t=20s) [00:20]

## Confluence (2)
### NIFTY 5m long at trendline + EMA 50 + PDC confluence
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** EMA 50 (close), rising trendline/channel, previous day close (PDC) line, confluence, previous day close, trendline support, two targets
- **Setup:** Uptrend on 5m with price above EMA 50 and a rising trendline channel; next day price returns to the area where trendline, EMA 50 and previous-day close meet.
- **Entry:** Long after a green reaction candle from the PDC/EMA 50/trendline area (entry ~24,265 on 30 Jul shown on position tool).
- **Stop loss:** Below the confluence area (~24,224 on chart).
- **Target:** Target 1 ~24,300 and Target 2 ~24,330 drawn on chart; both reached by a large green candle.
- **Filters:** None readable.
- **Testable:** True — On 5m: ema50 = EMA(close,50); pdc = prior session close. Long when low <= max(pdc, ema50)*(1+tol) and close > open and close > ema50 and ema50 rising; SL = min(low of last N bars, pdc) - buffer; T1 = entry + 1R, T2 = entry + ~1.6R. Trendline component omitted (discretionary).
- **Claimed:** None
- **Source:** [Trading Setups That Worked This Week || Trade Logic Series](https://www.youtube.com/watch?v=KnGweRCmB3Y) [06:53]-[07:23]

### Confluence entry: trendline + horizontal level + 200 EMA (graphic only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** EMA 200, trendline, horizontal support, confluence, strong bullish candle confirmation
- **Setup:** Graphic shows price pulling back to where a rising trendline, a horizontal level and the 200 EMA meet.
- **Entry:** Not stated on screen; graphic shows a large green candle from the confluence followed by 'JACKPOT' caption.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Not shown.
- **Testable:** False — Visual-only reference; rules not stated (audio pending). Could be approximated as: low touches EMA200 and horizontal support within tolerance in an uptrend, then bullish engulfing -> long, but this is not stated.
- **Claimed:** None
- **Source:** [Advanced Gold Trading Psychology 2024](https://www.youtube.com/watch?v=XY6cSGJTiyo) [02:03]-[02:49]

## Support/Resistance Zones (2)
### Gold short from resistance zone to support with fixed risk/reward (volume-profile context)
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** Visible-range volume profile (POC), support/resistance zones, supply zone / resistance, risk-reward position sizing
- **Setup:** On the 1h Gold (XAUUSD) chart, horizontal support and resistance zones are drawn (blue rectangles) with a volume profile marking high-volume nodes; price approaches a resistance/supply zone (top red box).
- **Entry:** Short entry near the marked resistance zone (entry drawn where red risk box meets green reward box). Exact trigger not stated in frames.
- **Stop loss:** Fixed stop above the resistance zone (top of the red box); stop distance visible in the position tool.
- **Target:** Lower target at a support zone (bottom of the green box); Risk/Reward ratios shown on the tool ranged roughly 1.4 to 4.1 (e.g. 1.51, 1.58, 1.72, 2.74, 1.81, 4.13).
- **Filters:** None stated from frames.
- **Testable:** False — Entry/exit rule is not precisely defined from frames (no exact level, confirmation candle or volume-profile threshold stated). Only a visual 'short at resistance zone, stop above, target at support with set RR' is shown; would need the audio/exact levels to code.
- **Claimed:** '$35,000+ booked live on YouTube'; account panel shows total Profit 36,908 and Balance 36,908 with the main winner XAUUSD sell 20 lots 4615.04->4597.31 = +35,460
- **Source:** [$35000 Booked live on YouTube #trading #gold](https://www.youtube.com/watch?v=LL5C4txOwh0) [00:00]-[00:59]

### Support-zone breakdown short below falling MAs
- **Style / TF:** scalping · intraday (likely 1m-3m; not shown)
- **Indicators / concepts:** two moving averages (lengths not shown), support/resistance zones, lower high, breakdown, trend following
- **Setup:** Price rejected from upper resistance zone, falls below both MAs which turn down; makes a lower high under a small resistance zone (~43,800) and presses on a support zone (~43,760).
- **Entry:** Implied: short (or buy put) when price breaks below the support zone.
- **Stop loss:** Not shown; logical reference is the small resistance zone above (~43,800).
- **Target:** Not shown; price reached the marked line ~43,731 and then ~43,600.
- **Filters:** Price below both falling moving averages.
- **Testable:** True — fast_ma < slow_ma, both falling; close < fast_ma; support = recent swing-low zone; short when close < support_low; stop above last lower high; target next level / fixed RR. Zone definitions and MA lengths are assumptions.
- **Claimed:** None
- **Source:** [Scalping strategy 🔥 #trading #banknifty #nifty50 #nifty #trader #trading #sharemarket #stockmarket](https://www.youtube.com/watch?v=nF7De_Z2Wnc) [00:00]-[00:42]

## Horizontal Level (2)
### Short after rally top at horizontal level (shown trade)
- **Style / TF:** intraday · 
- **Indicators / concepts:** green stepped trailing band (supertrend-like, unnamed), blue moving-average-like line, horizontal level, reversal after rally, fixed SL/TP box
- **Setup:** Strong intraday rally with price above a green stepped trailing band; price stalls/ranges at the top near a horizontal red level.
- **Entry:** Short at the horizontal red line as price turns down from the top (exact trigger not stated).
- **Stop loss:** Above the recent high (red risk box); position panel shows S/L 49,003.6 vs current price 48,875.5.
- **Target:** Green reward box below entry; drawn reward appears larger than risk (about 1.5-2R visually), hit by a large bearish candle.
- **Filters:** Not stated. Trade open time Jan 21, ~22:10 (platform time).
- **Testable:** False — Visual-only: entry trigger and indicator settings not shown; could be approximated as short when close breaks below a supertrend-style trailing band after an extended rally, SL above swing high, TP ~1.5-2R, but this is an assumption.
- **Claimed:** Title/caption: 'Back to back targets today', 'Trades of the Day Done right'.
- **Source:** [Back to back targets today!✅💰 #trading](https://www.youtube.com/watch?v=Ma-V3gZkfL0) [00:15]-[00:19]

### Breakout trading
- **Style / TF:** intraday · 
- **Indicators / concepts:** horizontal level, breakout
- **Setup:** Price comes up from below toward a horizontal level (caption 'Price neeche se level ki taraf aata hai').
- **Entry:** When price breaks above the level ('aur usko break', 'yahan pe breakout'); exact trigger (close vs touch) not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — level = rolling_max(high, N)[-1] (N undefined); long when close crosses above level
- **Claimed:** None
- **Source:** [Check Out The Related Video Below For The Full Video](https://www.youtube.com/watch?v=rRfTY4FR7BM) [00:26]-[00:32]

## Flag And Pole (2)
### Bull/bear flag via parallel channel breakout
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** parallel channel, flag and pole, trend continuation, parallel channel
- **Setup:** Established trend (HH/HL for bull flag, LH/LL for bear flag); price forms a counter-trend channel (draw parallel channel touching wicks/bodies).
- **Entry:** Enter on breakout out of the channel in trend direction (bear flag: breakdown below channel = sell; bull flag: break above = buy).
- **Stop loss:** Bear example: above recent swing with buffer (needed 5.5-7, used 6.7). Bull example: at the low of the support bar/zone, rounded up (9.1 -> $10).
- **Target:** 1:2 RR (examples ran to 1:4).
- **Filters:** None stated beyond trend direction.
- **Testable:** True — Fit linear regression channel over last N bars opposite to trend slope; enter on close outside channel in trend direction; SL = channel opposite extreme + buffer; TP = 2R.
- **Claimed:** None
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [40:42]-[43:48]

### Nifty 5m flag & pole (rectangle) breakout
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** one white moving line on chart (type not legible), flag and pole, consolidation box, breakout, continuation
- **Setup:** A sharp impulsive rally (pole) followed by a sideways consolidation drawn as a rectangle (flag) above the rally start, staying above the white line on the chart.
- **Entry:** Long when a 5m candle breaks and closes above the top of the consolidation rectangle (Trade 2 entry ~19,645 after box top ~19,638). Executed by buying Nifty 12 Oct 19500 CE.
- **Stop loss:** Below the consolidation (Trade 2 stop ~19,618, near the lower part of the box).
- **Target:** Position box target about 2x the risk (Trade 2 target ~19,697); drawing shows continuation roughly equal to the pole.
- **Filters:** Intraday NSE session; earlier breakout attempt at ~11:30 failed and was stopped/exited before the successful 12:05 breakout.
- **Testable:** True — On 5m bars: pole = rise of >= X points within N bars; flag = next M bars with (max(high)-min(low)) < k*pole and low above pole midpoint; entry long when close > flag_high; stop = flag_low (or flag midpoint); target = entry + 2*(entry-stop). Thresholds X,N,M,k are not given in the video.
- **Claimed:** Kite P&L screenshot shows total day P/L +2,02,587.50 after Trade 2; Trade 1 shown +31,797.50.
- **Source:** [Nifty Flag & Pole Breakout || Technical Series || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=zm9emzopBi0) [02:45]-[05:27]

## Value Area Low (2)
### Long at VAL of fixed-range volume profile with ~1:2 RR
- **Style / TF:** intraday · 
- **Indicators / concepts:** Fixed Range Volume Profile (VAL), value area low, risk-reward ratio
- **Setup:** After a sharp decline, price trades back up to the value area low (VAL) of a fixed-range volume profile; chart line labelled 'VAL-FRVP'.
- **Entry:** Long position tool placed on the VAL-FRVP line (entry trigger candle not shown or spoken).
- **Stop loss:** Below entry (red box); exact level not readable, implied by RR 2.03 to be about half the target distance.
- **Target:** Target 15.0 points (0.367%) above entry; risk/reward ratio 2.03. Speaker: take the trade only if the risk-reward makes sense.
- **Filters:** None stated.
- **Testable:** True — Approximate: choose a range (e.g. prior session), build volume-by-price from OHLCV bars, compute 70% value area -> VAL. Go long when close reclaims VAL after trading below it; SL = entry - (target/2), TP = entry + 0.367% (RR ~2). Range selection is discretionary in the video.
- **Claimed:** None
- **Source:** [Stop Predicting, Start Managing Risk 📊 #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=MrBvTodXB18&t=0s) [00:00]

### VAL (fixed-range volume profile) reclaim long with ~2:1 RR (background chart)
- **Style / TF:** intraday · unknown (lower intraday)
- **Indicators / concepts:** Fixed Range Volume Profile (VAL), PDL (previous day low), value area low, rising channel after selloff, previous day low
- **Setup:** Sharp selloff below the line labelled 'VAL- FRVP', low near the 'PDL' level, then price grinds up in a rising channel back toward VAL.
- **Entry:** Long position placed at/just above the VAL-FRVP line as price reaches the top of the channel (exact trigger not stated on screen).
- **Stop loss:** 7.4 points (0.181%) below entry; shown risk amount 750.
- **Target:** 15.0 points (0.367%) above entry; amount 1506.76; risk/reward ratio 2.03.
- **Filters:** None stated on screen.
- **Testable:** False — Visual-only and not explained; could approximate as: compute session/fixed-range volume profile VAL; after close crosses back above VAL from below, go long, SL = 0.18% below, TP = 2x risk. Rule not confirmed without audio.
- **Claimed:** None
- **Source:** [What To Do After A Big Trading Loss 🧠 #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=V-d_Pb9tyaI) [00:00]-[00:28]

## Gap Up (2)
### Gap-up consolidation zone breakdown short with T1 breakeven stop
- **Style / TF:** intraday · intraday (exact timeframe not readable)
- **Indicators / concepts:** Fibonacci retracement grid (levels not readable), gap up, consolidation zone, zone breakdown, risk-reward box, two targets, move stop to breakeven
- **Setup:** NIFTY opens with a gap up after a prior down-move, makes a small rally and then drifts sideways/down into a shaded zone near the gap-up opening area.
- **Entry:** Short NIFTY when a candle breaks below the shaded zone (Telegram 'Planning Short entry in NIFTY' then 'Sell Now', with '25350 PE' as the option instrument, ~11:15 AM).
- **Stop loss:** Red box above the zone (just above the consolidation); after Target 1 hits, shift SL to breakeven.
- **Target:** Two targets marked in the green box below entry (Target 1, Target 2); exact levels not readable. Book profits at Target 2.
- **Filters:** Signal came late morning (11:11-11:15 AM); after a gap-up open.
- **Testable:** False — Zone is hand-drawn and target levels unreadable. Approximation: on gap-up days, define range of bars after the opening push until ~11:00; short on close below range low; SL = range high; T1 = 1R (then SL to entry), T2 = 2R. Ratios are assumptions, not shown.
- **Claimed:** Target 1 hit and Target 2 'smashed' on this trade; app shows realised returns +Rs 88,949.25 that day.
- **Source:** [Great day in Indian Market 🚀 #trading #stockmarket #nifty](https://www.youtube.com/watch?v=N141zGUPjHc) [00:00]-[00:51.5]

### Opening-candle breakout long (Trade 1)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** white line on chart, gap up, breakout above line, horizontal ray alert
- **Setup:** 10 Oct 2023: Nifty opens with a strong green 5m candle above the white line/horizontal level.
- **Entry:** Long near ~19,598 just after the first candle (bought 19500 CE).
- **Stop loss:** Below the first candle low (~19,576).
- **Target:** Position box target ~19,665 (about 3x risk visually).
- **Filters:** TradingView alert 'NIFTY, 5 Crossing Horizontal Ray' shown.
- **Testable:** False — Exact reason for entry is spoken; only the position box is visible, so the trigger is not specified.
- **Claimed:** 19500 CE sold at 158.37 / 158.27; total P/L +31,797.50 shown.
- **Source:** [Nifty Flag & Pole Breakout || Technical Series || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=zm9emzopBi0) [01:51]-[02:35]

## Consolidation Range (2)
### Type II: range breakout then buy
- **Style / TF:** intraday · 
- **Indicators / concepts:** consolidation range, breakout, retest
- **Setup:** After an up-move, price chops inside a horizontal range (two horizontal lines).
- **Entry:** Price breaks out above the range top (caption 'taraf breakout deta hai'); a small candle/box is drawn just above the top line and a buy is marked (caption 'buying karte hain').
- **Stop loss:** Not stated.
- **Target:** Arrow drawn sharply upward; no level stated.
- **Filters:** None
- **Testable:** True — range_hi=max(high,N); range_lo=min(low,N); require (range_hi-range_lo)/close small; long when close>range_hi (optionally after a small pullback holding above range_hi). N, stop and target not given.
- **Claimed:** None
- **Source:** [How to Read Trading Charts? #trading #forex](https://www.youtube.com/watch?v=Np7prJZnJQo) [00:36]-[00:38]

### 5m range breakout above marked resistance zone, buy calls
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** two EMAs (legend partly visible, values not readable), consolidation range, resistance zone breakout, support zone
- **Setup:** Index has been ranging between a marked upper resistance zone and lower support zone on the 5m chart, with price riding above the short MAs.
- **Entry:** Buy ATM/near-ATM call option when the index breaks and holds above the upper resistance zone.
- **Stop loss:** Not shown on screen.
- **Target:** Not shown; position exited after a quick move (sell market order).
- **Filters:** Trades taken near the market open (~09:30-09:45 IST).
- **Testable:** True — On 5m index OHLCV: define range high = max(high) of prior consolidation (e.g. previous N bars / previous session range); go long when close > range_high and close > EMA_fast > EMA_slow; exit after fixed points or at next bar weakness. Exact SL/TP not shown.
- **Claimed:** End card: '4 live scalping trades full video on YouTube'; P&L figures on positions screen unreadable.
- **Source:** [Live option scalping #banknifty #nifty #sharemarket #stockmarket #intradaytrading](https://www.youtube.com/watch?v=8lzklynLNuY) [00:00]-[00:34]

## Round Number (2)
### Gold $5,000 round-number hold/exit rule
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** round number, psychological level, close-based exit
- **Setup:** Gold trading around the $5,000 round number.
- **Entry:** 'Long if sustains above $5000'; 'Above that its bullish'.
- **Stop loss:** 'Exit below round number of $5000' / 'If closes below!! We are OUT'.
- **Target:** Not stated for this rule; later the plan targets the $5,020 high and beyond.
- **Filters:** None stated beyond holding above the level; 'sustain' is not quantified.
- **Testable:** True — level = 5000 (generalise: nearest 100 round number). long_signal = close > level for k consecutive bars (k undefined); exit = close < level.
- **Claimed:** None
- **Source:** [#trading gold on Friday](https://www.youtube.com/watch?v=OHOPn9c1AW8) [00:34]-[00:41]

### Round-number stop-sweep reversal long (planned scenario)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** round number, liquidity sweep, stop hunt below base, reversal candle, order block
- **Setup:** A base forms above the bullish order block with buyer stop-losses resting just below it ('SL' drawn under the base). Expected path sketched: price drops through the base to the 'Round number' line (about 5,000).
- **Entry:** If price reaches the round-number line and gives a (reversal) candle there, take a long immediately (captions 'Iss line se jo... candle deta', 'Hum turant chhote...').
- **Stop loss:** Small stop (caption suggests a small stop-loss at the round number); exact placement not visible.
- **Target:** Sketched arrow from the round number up to about 5,400.
- **Filters:** Only if the sweep actually occurs; this scenario was drawn but not the trade that was executed.
- **Testable:** False — Reversal-candle definition and stop distance are not visible in frames; idea only: if low <= round_level (multiple of 100/1000) after taking out base lows and bar closes bullish -> buy, sl below bar low.
- **Claimed:** None
- **Source:** [What a successful YouTube Live with 28,000+ people watching #trading](https://www.youtube.com/watch?v=TcowdiAR11o) [00:21]-[00:40]

## V-Shape Recovery (2)
### Sell breakdown of consolidation after V-shape bounce, hold with open TP
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** V-shape recovery, consolidation breakdown, short selling, holding winners, open take-profit
- **Setup:** Gold falls sharply, then retraces in a V shape; price then stalls in a small sideways/rising cluster under a horizontal line drawn at the bounce high.
- **Entry:** Short as price breaks down out of that small consolidation (drawn arrow pointing down, caption 'tod raha hai' = breaking). Exact trigger not legible.
- **Stop loss:** Red stop box drawn above the consolidation; caption refers to 'stop loss placement'. Exact level not legible.
- **Target:** No fixed TP; take-profit left open and the trade held while price fell; green box drawn far below entry.
- **Filters:** None shown.
- **Testable:** False — Partly codable: detect sharp drop, V-retrace, then low-range cluster below bounce high; short on close below cluster low; stop above cluster high; trailing exit. Thresholds and exit rule not given, so not testable as shown.
- **Claimed:** On-screen profit overlays rise to $15,000-$16,000 on this trade; total P/L panel briefly shows +$2,555.60 / +$1,675.60 on another view.
- **Source:** [The Power Of Holding A Winning Trade 📊](https://www.youtube.com/watch?v=qsQWHQBp8tU) [00:06]-[00:16]

### V-shape recovery through sell-off levels (visual only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** V-shape recovery, sell-off leg levels, seller exit, zero-risk level
- **Setup:** A rising range is followed by a sharp sell-off; price then recovers in small steps back up through horizontal levels drawn from the sell-off leg.
- **Entry:** Not stated. The opening chart labels a level inside the recovery 'ZERO RISK' and circles candles there.
- **Stop loss:** Not shown.
- **Target:** Not stated; the continuation path is marked '70%' and rises above the pre-drop range high.
- **Filters:** None visible.
- **Testable:** False — Shape (sharp drop then stepwise recovery through levels of the drop) could be detected from OHLCV, but entry, stop and target rules are not given on screen.
- **Claimed:** '70%' written next to the continuation-up path (whether it is a probability or a move size is unknown).
- **Source:** [V- Shape Recovery Pattern](https://www.youtube.com/watch?v=hu12OyOTKT4&t=13s) [00:13]

## Consolidation Breakout (2)
### Daily breakout above multi-tested high (gold)
- **Style / TF:** swing · 1d, 4h, 1h, 15m
- **Indicators / concepts:** Fibonacci golden zone, consolidation breakout, pullback, liquidity sweep, round numbers, order block
- **Setup:** Daily: consolidation, breakout, healthy pullback into golden zone. Intraday: liquidity swept below round numbers 4300 and 4400 (double bottom on 15m). A daily high tested about four times has not broken.
- **Entry:** Go long when price breaks above that daily high (watch for gap-up or sideways open).
- **Stop loss:** Not stated.
- **Target:** 4H levels marked as target 1/2/3 (visual only).
- **Filters:** If market breaks down intraday, expect test of the most recent order block; sell on 5m with that OB as target 1. Speaker does not expect gold below 4300 (ultimate low).
- **Testable:** False — Target levels are chart-only; partial: long on daily close above a high touched >=4 times.
- **Claimed:** None
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=60s) [01:00]

### Range breakout target 1:3
- **Style / TF:** intraday · 
- **Indicators / concepts:** consolidation breakout, stop hunt below range
- **Setup:** Strongly bullish market that has consolidated; it previously trapped and took stops once and may do so again.
- **Entry:** Buy (pre-set by host) inside/at the consolidation.
- **Stop loss:** Placed further below (below a prior red candle) with extra space, because price may sweep stops again.
- **Target:** 1:2 initially; if price breaks out of the range, extend to 1:3 because range breakouts tend to give a strong move.
- **Filters:** None
- **Testable:** False — Stop/candle choices were pointed out on screen; only general idea (extend target to 3R on range breakout) is codable.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 2 || Booming Bulls](https://www.youtube.com/watch?v=TiAKZTYq0dY) [24:29]-[25:30]

## Fake Breakout (2)
### Fake breakout (bull trap) filter via RSI bearish divergence
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** RSI 14 (close), fake breakout, bull trap, resistance zone, bearish divergence, support zone
- **Setup:** Price approaches a resistance zone defined by a prior swing high and breaks marginally above it.
- **Entry:** Not stated (audio pending). Drawing shows the breakout candle above resistance with RSI lower high flagged as fake; arrow then points down to the support zone, implying a short / avoiding the long after the failed breakout.
- **Stop loss:** Not shown.
- **Target:** Arrow drawn down to the support zone at prior swing lows.
- **Filters:** RSI must make a lower high versus the RSI value at the previous swing high (divergence) for the breakout to be considered fake.
- **Testable:** True — On 15m: R = highest high of prior swing (e.g. pivot high lookback N). If high > R and RSI14 at current pivot high < RSI14 at prior pivot high -> flag fake breakout; enter short on close back below R; target = prior swing-low support zone; stop above breakout high (stop/entry not stated, assumption).
- **Claimed:** None
- **Source:** [How To Identify Fake Breakouts? || Bull Trap || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=SxQwiHBfHUs) [03:12]-[05:23]

### Distrust direct breakouts without consolidation or pullback
- **Style / TF:** intraday · 
- **Indicators / concepts:** fake breakout, resistance level, consolidation, pullback, overextension
- **Setup:** Price breaks above a horizontal resistance level.
- **Entry:** Not shown. Visible rule: if the breakout move happens without any consolidation or pullback, the market is overextended; do not trust such direct breakouts.
- **Stop loss:** Not shown.
- **Target:** A yellow 'Target' line above resistance is drawn on the example chart; how it is set is not shown.
- **Filters:** Presence of consolidation or pullback around the breakout (not quantified).
- **Testable:** True — res = rolling max(high, n)[1]; breakout = close > res; direct = breakout reached after m consecutive bars with no range compression (e.g. ATR(m) >= k*ATR(n)) and no lower close (no pullback) -> flag breakout as untrusted; n, m, k undefined in video
- **Claimed:** None
- **Source:** [How to Identify Fake Breakouts? || Booming Bulls #shorts](https://www.youtube.com/watch?v=TtboAdRE3hY) [00:13]-[00:51]

## Change Of Character (2)
### CHoCH: break of last lower high, target the next higher lower high
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** change of character, lower highs, liquidity magnet, market structure
- **Setup:** Downtrend with a sequence of lower highs; price makes new lows near the bottom of the move.
- **Entry:** Not shown explicitly; the key event marked is price breaking above the most recent minor lower high (line at about 22:12-22:20).
- **Stop loss:** Not shown.
- **Target:** Magnet icon placed at an earlier, higher lower-high line; price reaches it (about 22:30-23:00).
- **Filters:** None visible.
- **Testable:** True — Track swing highs in a downtrend (each lower than previous). CHoCH when close > most recent lower high. Target = next earlier lower high above. Entry/stop not shown, so assume entry at CHoCH close and stop below the latest swing low for testing.
- **Claimed:** None
- **Source:** [Change Of Character Strategy Explained 📊](https://www.youtube.com/watch?v=-3Dlh1fFJJQ&t=72s) [01:12]

### Change of character (CoC) entry
- **Style / TF:** intraday · 
- **Indicators / concepts:** change of character
- **Setup:** A move looks weak ('chhapri move') and you expect a reversal but have no clear entry level.
- **Entry:** Wait for a small change in character of the move, then enter.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None stated.
- **Testable:** False — CoC not defined in the transcript; speaker says no prime example visible.
- **Claimed:** None
- **Source:** [Never Trade Without Knowing This Liquidity Rule! #trading](https://www.youtube.com/watch?v=lz7WCjHUnCs&t=188s) [03:08]

## Panic Point (2)
### PPT - buy after FOMO/discount buyers' stop-losses are hit
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** panic point, stop-loss hunt, liquidity sweep, discount pullback, trend continuation, FOMO traders
- **Setup:** Strong trend (explosive rally with the biggest candle/move). Afterwards price pulls back with red candles into a 'discount' area where late buyers enter and place stop-losses below nearby candles/the pullback base.
- **Entry:** Wait until price drops to the panic point where the discount buyers' stop-losses get hit. There, enter long on just one candle's rejection, or on a cross of that candle's high, or on its body.
- **Stop loss:** Below the rejection/entry candle.
- **Target:** Not stated precisely; he expects 'momentum'/'rocket' after the stop hunt. Drawn arrows on chart point back up to and above the prior high.
- **Filters:** Only in a clear trend (example is a strong uptrend). Speaker says to view the stop-hunt on the 1-minute chart.
- **Testable:** True — impulse = close/close.shift(N)-1 > X (strong uptrend); base_low = low of the first consolidation after the impulse (or recent swing low of pullback); sweep = low < base_low; trigger at bar i where sweep occurred and candle shows rejection (close > base_low or long lower wick); enter long when high[i] is crossed on next bars; SL = low[i]; exit at prior swing high or fixed RR (not given).
- **Claimed:** Calls the post-sweep move 'one of the OG momentum' moves; no win rate given.
- **Source:** [PPT Strategy Explain](https://www.youtube.com/watch?v=-siY8LnhnE8&t=89s) [01:29]

### PP - Panic Point reversal
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** panic point, trend reversal, bottom catching
- **Setup:** Market is falling sharply (a steep sell-off). The speaker calls the extreme of this fall the 'peak panic point'.
- **Entry:** Buy near the bottom of the sharp fall, expecting the market to change its trend. The speaker says he entered slightly above the actual bottom. Chart shows a long position opened right at the low of the sell-off, just after a large green candle.
- **Stop loss:** Not stated verbally. The position tool on screen shows the stop just below the low of the fall (0.30133, about 0.49% risk).
- **Target:** Not stated verbally. The position tool on screen shows target 13.14721 (21.46%) with risk/reward ratio 43.63.
- **Filters:** None stated.
- **Testable:** False — Not codeable as stated: 'peak panic point' is not defined by any measurable condition (no rule for how large the fall must be or what confirms the bottom). Stop below swing low is only visible on the chart.
- **Claimed:** Speaker calls his silver PP trade a great trade ('mast trade'); position tool shows RR 43.63.
- **Source:** [Master PP & PPT Strategy](https://www.youtube.com/watch?v=iFDWG1-54vU&t=5s) [00:05]

## Stop (Pause Inside A Move) (2)
### Stops-in-the-move: complicated rise holds, easy rise fails
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** stop (pause inside a move), move quality, support from pullback levels
- **Setup:** Identify an up-move and count the 'stops' (pauses/small pullbacks) it made on the way up.
- **Entry:** Not stated as an order; reading rule: if the rise made stops and price then falls easily, expect buyers at the stop and the fall not to sustain (bullish at stop). If the rise was easy with no stops, expect it to fall.
- **Stop loss:** Not stated.
- **Target:** Not stated; drawing shows a bounce from the stop level to above the prior high.
- **Filters:** Easy fall into the stop -> stop likely gets taken; complicated/choppy fall -> the stop may not hold.
- **Testable:** True — On 1m: split an up-leg into pivot lows; stops = count of pullback pivots inside the leg. If stops >= 2 and the next decline reaches the most recent stop level with large bearish bars, buy at that level; if stops == 0 (straight rise), favour short on first reversal. Definitions of 'easy' vs 'complicated' (bar overlap/ pullback count) are assumptions.
- **Claimed:** None
- **Source:** [Every Trader Must Know This Chart Reading](https://www.youtube.com/watch?v=lKJvDnU5jaw&t=45s) [00:45]

### Short from resistance chop, partial exit at mid-move stop (support)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** stop (pause inside a move), support, resistance, partial exit, breakdown
- **Setup:** Price has rallied from a range low back up to the range-top resistance line. Inside that rally there is a 'stop' (a pause/base in the middle of the move), marked with a horizontal line; that stop acts as support.
- **Entry:** After price goes up and chops/'troubles' around the resistance for a while, take the trade when a red candle forms there (drawn near the resistance line after the chop).
- **Stop loss:** Not stated.
- **Target:** Partial exit at the mid-move stop (support) level. If unlucky, exit with micro profit. If the stop level breaks down, hold for a big move ('big money for this level').
- **Filters:** If price falls quickly (early) to the stop level, the chance of it taking support there is higher (i.e. expect a bounce there).
- **Testable:** True — On 1m bars: resistance = prior range high; detect a rally leg from range low to resistance; stop_level = low of the last consolidation/pivot low inside that leg. When price trades near resistance for N bars (chop) and a bearish candle closes, short at close. Book 50% at stop_level; if close < stop_level, trail remaining for extension. Definitions of 'stop' and 'chop' are approximations of the drawing.
- **Claimed:** None
- **Source:** [How to support work stop](https://www.youtube.com/watch?v=uJrNki5ub_U&t=6s) [00:06]

## Shooting Star (1)
### Shooting Star bearish candle
- **Style / TF:** swing · 
- **Indicators / concepts:** Shooting Star, candlestick pattern, long upper shadow, bearish
- **Setup:** Not shown. No prior-trend condition appears on screen.
- **Entry:** Not shown. Candle definition: long upper shadow, little or no lower shadow, small real body near the low of the bar.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — body = abs(close - open); upper = high - max(open, close); lower = min(open, close) - low; rng = high - low; shooting_star = upper >= k1*body and lower <= k2*rng and max(open, close) <= low + k3*rng (k1,k2,k3 undefined in video); signal = bearish
- **Claimed:** None
- **Source:** [Shooting Star Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=-25-3yAfVjc) [00:05]-[00:13]

## False Breakout (1)
### Short after false breakout (trap) above prior high, target support zone
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** false breakout, trap, support as target, risk-reward tool
- **Setup:** Price rallies to a prior swing high (green horizontal line), pokes slightly above it, and turns back down.
- **Entry:** Short at the bearish turn after the break above the high (captions 'Yahan pe price ne breakout kiya, trap banaya aur short kiya').
- **Stop loss:** Above the high of the trap; shown as 3.182 (caption 'Stop loss 3 dollar ka hai').
- **Target:** Support zone below (caption 'Support kya tha? ... yahan tak support tha to yahan pe aaya'); shown as 17.338, R:R 5.45.
- **Filters:** None shown.
- **Testable:** True — prior_high = last swing high; trigger when high > prior_high and close < prior_high (failed breakout); entry = close; stop = high of trap bar(s); target = top of nearest support zone / prior swing low cluster; record R:R.
- **Claimed:** Example trade reached the support target with R:R 5.45.
- **Source:** [This TradingView Tool Makes Risk Easy To Understand](https://www.youtube.com/watch?v=-cVsv7CrYc4) [00:40]-[00:58]

## Value Area (1)
### Previous-day FRVP value area re-entry short with order block and liquidity sweep
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fixed Range Volume Profile (FRVP), Value Area High, Value Area Low, POC (orange line inside zone), value area, order block, liquidity sweep, re-entry into value area
- **Setup:** Anchor FRVP from the previous day's opening (16:00 shown) to current; mark VAH and VAL. Price is trading above the value area high after a rally. A bearish order block is marked at the recent high where price swept two prior levels.
- **Entry:** Sell when price comes back inside (below) the value area high from the order block zone (captions 'jab ye andar ghusta hai', 'sell ka plan karte hain').
- **Stop loss:** Above the order block high; stops shown of about 9.2-10.7 points (0.22-0.25%); caption says the stop should be about $8 to $9; 'stop loss rakho limited'.
- **Target:** Downside targets shown 17.5-31.5 points; RR shown 1.88, 2.02, 3, then 4.51-4.98 on the final position (target 15.993 pts / 0.38%). Caption: keep TP open ('apna TP rakho open') and aim to capture more points.
- **Filters:** Gold, 5-minute chart; FRVP anchored from previous day's 16:00 open. Caption: no scalping.
- **Testable:** False — Partially codable: compute volume profile from prior day 16:00 to now (needs volume per bar), derive VAH/VAL; short when close crosses back below VAH after a new high that sweeps two prior swing highs; stop above swept high (~$9), target RR>=2. Order block selection is discretionary and visual, so not fully testable as stated.
- **Claimed:** Single trade P/L shown about +$13,676 to +$13,852; overlays '$11,000' and '$14,000'. Qty 70 on one position.
- **Source:** [Watch Full Video! || Checkout the Related Video!](https://www.youtube.com/watch?v=-te42WFge6g) [00:12]-[01:20]

## Central-Bank Event (1)
### BTC drop after Bank of Japan rate hike (event pattern)
- **Style / TF:** swing · 1w
- **Indicators / concepts:** central-bank event, BoJ rate hike, historical drawdown analogue
- **Setup:** A Bank of Japan rate hike is scheduled/announced (graphic: +25 bps expected on Dec 19).
- **Entry:** Not shown. The graphic only implies bearish BTC expectation around the hike date.
- **Stop loss:** Not shown.
- **Target:** Not shown. Past declines listed as -23% (Mar 2024), -26% (Jul 2024), -31% (Jan 2025); chart labels read -23.06%, -26.61%, -31.89%. The fourth box is labelled '????'.
- **Filters:** Event date only: chart markers at Tue 19 Mar '24, Wed 31 Jul '24, Fri 24 Jan '25 and Fri 19 Dec '25.
- **Testable:** False — Not codable from OHLCV alone: needs an external list of BoJ rate-hike dates. With the dates hard-coded an event study is possible (measure BTC weekly max drawdown in the weeks after each date), but there are only 3 samples and no entry/stop/target rules are shown.
- **Claimed:** On-screen claim: every BoJ rate hike was followed by a Bitcoin dump of over 20% (3 instances: -23%, -26%, -31%).
- **Source:** [#trading BITCOIN on 19th December](https://www.youtube.com/watch?v=-Xzf-DnS1Gs) [00:00]-[01:16], chart zoom at [00:27]-[00:55]

## Oversold (1)
### Nifty weekly lower Bollinger Band bounce
- **Style / TF:** swing · 1w
- **Indicators / concepts:** Bollinger Bands (middle band hidden; default settings implied), oversold, mean reversion
- **Setup:** Nifty touches or closes below the lower Bollinger Band on the weekly chart (oversold).
- **Entry:** Expect a bounce; can be used as a swing/long-term buying opportunity; takes weeks, not days.
- **Stop loss:** Not stated.
- **Target:** Not stated (historical bounces after lower-band touches).
- **Filters:** None
- **Testable:** True — weekly: bb=BB(close,20,2); signal when close<lower or low<=lower; evaluate forward returns over 4-26 weeks
- **Claimed:** Each lower-band touch historically gave a bounce (per speaker).
- **Source:** [Should You Invest in the Stock Market Right Now?](https://www.youtube.com/watch?v=03vmP-pS7AY) [03:06]-[04:08]

## Day High Breakout (1)
### Institutional Index Option Buying Setup (Nifty + BankNifty synchronized breakout)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** day high breakout, day low breakdown, pattern breakout, inter-index confirmation, crucial level
- **Setup:** Mark the crucial level on both NIFTY 50 and NIFTY BANK 5m charts: day high, day low or a pattern breakout level (blue horizontal line in examples).
- **Entry:** Enter (buy options in the breakout direction) only when Nifty and Bank Nifty both break their respective level together on the same 5-minute candle.
- **Stop loss:** Not stated on screen.
- **Target:** Not stated on screen; examples show extended trend moves after the joint breakout.
- **Filters:** Entry signals only after 10:00 AM. Both indices must confirm on the same candle.
- **Testable:** True — On 5m bars after 10:00 IST: dh_n = running day high of NIFTY up to prior bar, dh_b = same for BANKNIFTY; long if close_n > dh_n and close_b > dh_b on same bar timestamp; short if close_n < dl_n and close_b < dl_b. Day high/low computed from session start (09:15) to prior bar. SL/target must be chosen (e.g., opposite side of breakout candle, 1:2 RR) since not given. 'Pattern breakout' levels are discretionary and untestable.
- **Claimed:** Slide says 'This setup has a high probability and Nifty/Bank Nifty both give very good moves'; no numbers.
- **Source:** [Options Trading Strategy 2023 || Nifty BankNifty || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=0MasZZQiL5s) [01:48]-[05:40]

## Support / Demand Level (1)
### Long at support with pre-drawn risk-reward (position tool)
- **Style / TF:** scalping · 3m, 5m
- **Indicators / concepts:** support / demand level, pullback entry, defined risk-reward, process over prediction
- **Setup:** Price pulls back to a horizontal support/demand level under a down-sloping trendline; trader prepares a long with the position tool before committing.
- **Entry:** Long near the support level (entry line of the long position tool set at the demand zone).
- **Stop loss:** Below the support / recent swing low (red risk box of the position tool).
- **Target:** Above entry at a resistance/prior level (green reward box); Risk/Reward Ratio displayed per trade (e.g. 1.11, 1.17, 1.22, 1.40; one drawing 5.22).
- **Filters:** None stated visually.
- **Testable:** True — Identify a horizontal support (recent swing lows cluster); on a pullback tag of that level enter long; stop = support - buffer; target = support + RR*risk. RR fixed per trade. Codeable approximately; 'support/demand' detection is heuristic.
- **Claimed:** None
- **Source:** [Markets reward discipline, not impulse.](https://www.youtube.com/watch?v=1c2-MVWRbFs) [00:13]-[01:07]

## Three Outside Down (1)
### Three Outside Down bearish pattern
- **Style / TF:** swing · 
- **Indicators / concepts:** Three Outside Down, candlestick pattern, bearish engulfing, opposite shading
- **Setup:** Not shown. No prior-trend condition appears on screen.
- **Entry:** Not shown. Pattern drawn as: candle 1 small green; candle 2 red with a body that opens above candle 1's top and closes below candle 1's bottom; candle 3 red, opening within candle 2's lower body and closing below candle 2's close.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — c1,c2,c3 = last 3 bars; c1.close > c1.open; c2.close < c2.open and c2.open > c1.close and c2.close < c1.open; c3.close < c3.open and c3.close < c2.close; signal = bearish (direction implied by name and down-arrows; entry/exit must be assumed)
- **Claimed:** None
- **Source:** [Three Outside Down Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=1cXpoKtOC8c) [00:02]-[00:13]

## Lower Highs (1)
### Gold 1m sell on breakdown below drawn zone (as shown)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** lower highs, zone breakdown, short position, risk-reward
- **Setup:** Gold sharply falling on 1m chart after a marked time (vertical line); price making lower highs into a horizontal white rectangle zone.
- **Entry:** Not stated; visually, shorts appear around pullbacks/rejection near the white zone and after price breaks below it.
- **Stop loss:** Not stated; short-position tool shows stop (red area) above the entry zone.
- **Target:** Short-position tool shows risk/reward 2.78 with target near the lower red/dotted line.
- **Filters:** None stated; vertical line suggests a specific event/time (unreadable).
- **Testable:** False — Untestable from frames: zone drawing, entry trigger and stop placement are discretionary/visual only; could approximate as short after 1m close below a prior consolidation low with RR ~2.8, but this is not stated.
- **Claimed:** Overlay '$50,000++ Youtube Live' (profit claim for the live session); trade list shows multiple winners and several stop-loss hits.
- **Source:** [#trading gold](https://www.youtube.com/watch?v=1SAZdMAZvIo) [00:05]-[00:16], [00:45]-[00:51]

## Point Of Interest (1)
### Daily POI + 4H Fibonacci golden zone + liquidity sweep short (gold)
- **Style / TF:** intraday · 1d, 4h, 5m
- **Indicators / concepts:** Fibonacci retracement (golden zone), footprint / order-flow delta, point of interest, supply zone, golden zone, liquidity pool sweep, order flow delta, top-down analysis
- **Setup:** Price retraces up into a daily-timeframe POI (supply zone) that overlaps the 4-hour Fibonacci 'golden zone' of the prior down-leg.
- **Entry:** On the intraday chart, price sweeps the liquidity pool above a prior high inside the zone; the sweep candle shows negative delta on the footprint chart; short after the sweep candle closes back down (short box starts there).
- **Stop loss:** Above the sweep high (red box top), as drawn.
- **Target:** Well below entry; chart label says all targets hit with a 500-pip fall from entry. Exact target levels not shown.
- **Filters:** Higher-timeframe confluence (daily POI + 4H golden zone); order-flow delta confirmation. Intraday chart time axis shows ~16:00-17:30.
- **Testable:** False — Needs footprint/delta data (not in OHLCV) and discretionary POI drawing. OHLCV approximation: 4h fib of last swing high->low, zone 0.5-0.618; daily supply = last down-candle base; on 5m, short when high > prior swing high inside zone and close < that high; stop = sweep high; target = 2-3R or swing low.
- **Claimed:** 'All targets smashed - 500 pips fall from the entry level'; '200++ pips in the pocket'; XAUUSD sell 3.34 lots profit 4,070.56.
- **Source:** [#trading Gold & TON](https://www.youtube.com/watch?v=1VJ_WNPob1Q) [00:24-00:57]

## Long Straddle (1)
### Event-day long straddle at consolidation zone
- **Style / TF:** intraday · 
- **Indicators / concepts:** curved moving line under price (type not labelled), long straddle, event day / budget day, consolidation zone, breakout / breakdown
- **Setup:** Budget day; MIDCPNIFTY consolidating sideways on a marked horizontal zone (~12,380-12,395) after an earlier rally and pullback.
- **Entry:** Buy ATM-area call and put together (12400 CE + 12375 PE, same expiry, equal quantity) via a basket order while price sits at the zone.
- **Stop loss:** Not shown; position was held through a drawdown of about -88,892 total P/L.
- **Target:** Exit the winning leg after a strong directional break; PE sold (1000 qty @ 309.85) after price fell below the zone to ~12,160. A blue horizontal line is drawn lower at ~12,083.90 (purpose not labelled).
- **Filters:** Shown on a scheduled high-impact event day (Union Budget).
- **Testable:** False — Needs option premiums (CE/PE prices), not OHLCV alone. An underlying-only proxy could flag event days where price ranges tightly around a level and then measure the breakout move size, but straddle P/L cannot be computed from OHLCV.
- **Claimed:** Single trade shown: total P/L +1,10,242.50 after the PE exit.
- **Source:** [Long Straddle Strategy on Budget Day #trading #optionstrading](https://www.youtube.com/watch?v=29XHJ47gQeg&t=5s) [00:05]

## Liquidity-Driven (1)
### Booming Bulls Supertrend (Lemonn Smart Invest algo, as described on app screen)
- **Style / TF:** scalping · 
- **Indicators / concepts:** Supertrend (name only), liquidity-driven, options buying, fixed risk-reward
- **Setup:** App text: short-term scalping approach capitalising on recurring market behaviour driven by liquidity movements; operates in range-bound and trending conditions with periodic pullbacks.
- **Entry:** Not disclosed (black-box algo).
- **Stop loss:** Fixed risk management framework; exact stop not disclosed.
- **Target:** Fixed risk-to-reward ratio of 1:1.5 per trade.
- **Filters:** Max 15 trades per day; NIFTY options buying; daily login required; drawdown 30.00% shown.
- **Testable:** False — Entry logic not shown; only a 1:1.5 RR and 15 trades/day cap are stated.
- **Claimed:** Ongoing P&L +Rs1,959 (1.96%) on Rs1,00,000; a past run stopped 10 Apr 26 at +Rs483 (0.48%); order history shows +5.5%, +5.89%, +6.16% on individual NIFTY 05 May 26 option trades.
- **Source:** [The Smartest Way to Trade Options Using Algo!](https://www.youtube.com/watch?v=2aw70ZxW_Dg&t=164s) [02:44]

## Overhead Zone / Supply Area (1)
### Gold long through prior-high levels into overhead zone (visual only)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** moving average (single line, period not readable), overhead zone / supply area, prior swing high levels, pullback base rectangles in an uptrend, break of structure, close all at target zone
- **Setup:** As drawn on the chart: gold trending up above a rising moving-average line on the wall-screen timeframes; a wide teal zone marked above price at the earlier swing-high area with two yellow horizontal lines just beneath it; during the rally small white rectangles mark the bases of each pullback (higher lows).
- **Entry:** Not readable. Visually, buys were held from the lower part of the rally (near the marked pullback rectangles / below the yellow lines); 4 positions were open. A long-position tool on the desk monitor shows entry at the base of the move with the stop box just below the recent lows.
- **Stop loss:** Shown only as the small red box under the entry on the position tool (below the latest base/low); no price readable.
- **Target:** Positions were closed manually with 'close all XAUUSD positions at market' once price had spiked through the yellow lines into the teal zone; the position tool shows a target box several times larger than the stop box (ratio not readable).
- **Filters:** Video title says weekend live trading; broker chart clock shows about 21:11 UTC+5:30 at the time of closing. A Forex Factory calendar tab is open in the browser.
- **Testable:** False — Not codable as shown: zone, lines and base rectangles are hand-drawn and no rules are legible. Rough proxy only: uptrend (close > rising MA on 15m); mark last swing-high band; buy on pullback that holds a higher low, stop below that low, exit when price trades into the prior swing-high band.
- **Claimed:** On-screen caption '$25,000+ BOOKED'; broker terminal shows floating profit of about +26,000 to +27,700 USD before closing (single trade, no win-rate claim).
- **Source:** [Weekend Live Trading in Gold 📈💰 #trading](https://www.youtube.com/watch?v=2eMpqs6aT4g) [00:00]-[01:07]

## Session Open (1)
### Negative/low RRR gold short after New York session marker candle
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** LuxAlgo Sessions (New York 13:00-22:00, London 07:00-16:00, Tokyo, Sydney), Negative RRR (custom indicator, name partly visible), session open, marker candle range, pullback entry, low risk/reward high win-rate
- **Setup:** XAUUSD 5m, inside the shaded New York session; a 2-candle block (green then red) is highlighted in pink near the session start with a horizontal line drawn from its low.
- **Entry:** After price breaks below the highlighted candle's low line, short on a small pullback candle (examples 21 Oct 19:35 and 22 Oct 19:35 chart time). Exact trigger not stated on screen.
- **Stop loss:** Above the pullback / under the highlighted block; stop box labelled e.g. 'Stop 18.555 (0.445%), Amount 750' and 'Stop 14.518 (0.358%), Amount 750'.
- **Target:** Target near 1:1: example 1 target 22.816 (RR 1.23), example 2 target 15.013 (RR 1.03, later shown as 16.552, RR 1.14). Example 1 box is then stretched to target 55.930 (RR 3.01).
- **Filters:** New York session only (session shading); fixed risk amount 750 per trade shown.
- **Testable:** False — Partially codable: in NY session on 5m, mark highlighted candle pair low; short on first pullback after a close below that low; SL above pullback high; TP = 1.0-1.2R. The rule for which candles get highlighted and the exact entry trigger are not shown without audio.
- **Claimed:** Monthly table: Apr 17 TP/4 SL/0 BE 80.95%; May 12/10/0 54.54%; Jun 14/6/1 70%; Jul 13/8/2 62%; Aug 16/2/3 88.88%; Sep 12/6/3 66.66%; Oct 15/7/0 68.18%; Nov 6/4/1 60%.
- **Source:** [A Brand New Trading Strategy is LIVE🔥](https://www.youtube.com/watch?v=2nI5FthxHA4) [00:01-00:42]

## Trend Identification (Uptrend) (1)
### Momentum breakout of range high in an uptrend (intraday)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** trend identification (uptrend), range / consolidation, break of range high, momentum breakout candle, projected target box
- **Setup:** Overall trend is up ('Hum logon ko uptrend'); price consolidates in a range ('range mein tha'); wait for the range high to be broken.
- **Entry:** Buy on the breakout of the range / prior high — enter on the large momentum breakout candle ('wale high ke breakout', 'Iss candle ko buy kar jaata').
- **Stop loss:** Not explicitly shown numerically; an earlier frame shows a Stop level and a Risk/Reward ratio of ~22.45 on the position panel.
- **Target:** A projected target box above entry; position closed for ~$16,000 (claimed Risk/Reward ~22.45).
- **Filters:** Trade taken during a live session; requires an established uptrend and a visible range before the breakout.
- **Testable:** True — Loosely codeable: define uptrend (e.g., price above rising MA / higher highs); detect a consolidation range over N bars; signal long when close breaks above the range high with an above-average range candle; stop below range low, target by R-multiple. Exact range definition, lookback, and candle-size threshold are not specified, so any backtest would use assumed parameters.
- **Claimed:** 'BOOKED $16,000 ON YOUTUBE LIVE'; position panel shows Risk/Reward ratio ~22.45.
- **Source:** [Powerful momentum and $16000 Booked live on YouTube #trading](https://www.youtube.com/watch?v=2oahzeFYWSM) [00:07.5]-[00:50.0]

## External Range Liquidity (1)
### Previous day/week high-low (ERL) sweep to internal range liquidity (IRL)
- **Style / TF:** intraday · 15m, 5m, 1m
- **Indicators / concepts:** previous day high/low, previous week high/low, external range liquidity, internal range liquidity, draw on liquidity, liquidity sweep
- **Setup:** Mark previous day high and low (and previous week high/low, most useful on Monday-Tuesday) as external range liquidity. Market sweeps that level (a wick sweep is acceptable).
- **Entry:** After the ERL level is swept, take the reversal trade (short after PDH/PWH sweep, long after PDL/PWL sweep), either immediately or on a pullback into an order block/FVG.
- **Stop loss:** Beyond the sweep (implied; shown on chart, not stated numerically).
- **Target:** The nearest internal range liquidity level inside the range; example trade shown was 1:2 RR. One trade per move; then build a new trade.
- **Filters:** Levels often get swept in London or Asian session (useful for early-morning trading in India). Speaker says draw-on-liquidity behaviour holds roughly 60-70% of the time.
- **Testable:** True — if high > prev_day_high and close < prev_day_high (wick sweep on 15m): short; target = most recent internal swing low inside the prior range; stop = sweep high; mirror for PDL. Same with prev_week high/low.
- **Claimed:** Draw on liquidity cycle works about 60-70% of the time (not 100%).
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=491s) [08:11]

## Inverse Fair Value Gap (1)
### Inverse fair value gap (IFVG) confirmation
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** inverse fair value gap, CISD, market structure shift
- **Setup:** A bearish FVG that was expected to push price down is broken (closed through) upward, or a bullish FVG is broken downward. Used when trader already has a directional bias from other factors.
- **Entry:** Enter in the direction of the break, on the retest of the broken FVG or directly on the break when bias is already set.
- **Stop loss:** Beyond the candle that broke the FVG.
- **Target:** Not stated.
- **Filters:** Acts as confirmation for an existing bias; usually a retest occurs.
- **Testable:** True — bear_fvg zone; if close > zone_high: mark bullish IFVG; long on retest of zone_high; stop below breaking candle low.
- **Claimed:** None
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=1658s) [27:38]

## Change In State Of Delivery (1)
### CISD reversal after liquidity sweep
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** change in state of delivery, liquidity sweep, fair value gap, MSS
- **Setup:** Liquidity (e.g., ERL swing high) is swept. In the swing that delivered price into the sweep, find the first candle of the opposite colour (for a short after a high sweep: the first red candle of the rally; for a long after a low sweep: the first green candle of the decline).
- **Entry:** Mark a line at that candle's body (not wick). CISD is confirmed only when a candle CLOSES beyond that body line. Then either enter immediately (larger stop) or wait for the FVG created by the move and enter on its retest (smaller stop, preferred).
- **Stop loss:** Above/below the sweep, or tighter at the FVG; exact placement shown on chart.
- **Target:** Not numerically stated (same target in both entry variants).
- **Filters:** CISD uses candle body; MSS is the wick-based version (a wick touch counts) and is treated as practically the same.
- **Testable:** True — after high sweep at bar s: find first bearish candle k in the up-swing before s; line=open[k] (body); if close < line: CISD short; wait for bearish FVG in that leg and short on retest; stop above sweep high.
- **Claimed:** None
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=1842s) [30:42]

## Inducement (1)
### Inducement hunt then order block entry
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** inducement, break of structure, order block
- **Setup:** Identify where a break of structure (wick-based) occurred; mark the low of the swing that produced that BOS as the inducement level.
- **Entry:** Do not trade until the inducement level is hunted (swept). After it is swept, look for a long from a deeper order block support.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** No trade before inducement level is taken.
- **Testable:** True — on bullish BOS, inducement = low of the swing leg that broke structure; wait until low < inducement; then long on touch of nearest bullish OB below.
- **Claimed:** None
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=2087s) [34:47]

## Optimal Trade Entry (1)
### Optimal trade entry (OTE) 0.705-0.79 Fibonacci
- **Style / TF:** swing · 
- **Indicators / concepts:** Fibonacci 0.705, Fibonacci 0.79, optimal trade entry, extreme discount
- **Setup:** Draw Fibonacci on the range; ignore the 61.8% golden zone.
- **Entry:** Buy (or sell) only when price retraces into 0.705-0.79 of the range.
- **Stop loss:** Beyond the range extreme (shown as ~90-100 pips in example).
- **Target:** At least 1:2; example reached about 430 pips vs ~90-100 pip risk.
- **Filters:** Fewer but higher-quality trades; suits patient traders (example setup took ~3 days).
- **Testable:** True — swing range lo..hi; long limit when price in [hi-0.79*(hi-lo), hi-0.705*(hi-lo)]; stop below lo; target >= 2R.
- **Claimed:** Example: risk ~90-100 pips, target ~430 pips.
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=2526s) [42:06]

## Turtle Soup (1)
### Turtle soup (wick liquidity sweep)
- **Style / TF:** intraday · 
- **Indicators / concepts:** turtle soup, liquidity sweep
- **Setup:** Price wicks beyond a liquidity level but closes back on the other side of it.
- **Entry:** Implied reversal trade; no explicit entry rule given.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None
- **Testable:** True — high > level and close < level => bearish turtle soup signal.
- **Claimed:** None
- **Source:** [Complete ICT Trading Guide for Beginners](https://www.youtube.com/watch?v=37uPX6Li-xE&t=2958s) [49:18]

## Supply/Demand Zones (1)
### USOIL long with EMA-trend + session zones, scaled exits
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** EMA 18, EMA 50, EMA 200, EMA Trend 100/200, LuxAlgo Sessions (New York 1300-2200), Definitive Candle Identifier, supply/demand zones, trend following with EMAs, trading-session timing, scaling out at targets
- **Setup:** USOIL (WTI) viewed on low timeframes with multiple EMAs and a highlighted New York session window; price reacting around drawn green/red zones.
- **Entry:** Long ('Buy Now') signalled when price set up for an up-move; exact trigger not specified on screen.
- **Stop loss:** Not shown on screen.
- **Target:** Scaled exits: 'First Target Hit' (move stop to make trade risk-free / book partial) then 'Final Target Hit - Book Profits'. Specific prices not shown.
- **Filters:** New York session 1300-2200 (LuxAlgo session marker); EMA alignment as trend filter.
- **Testable:** False — The EMA set (18/50/200 plus a 100/200 trend) and a session-time filter are codable, but no explicit entry trigger, stop, or target rule is stated, so it cannot be back-tested as presented.
- **Claimed:** On-screen Telegram: 'USOIL First Target Hit' and 'USOIL Final Target Hit - Book Profits'; no win-rate or P&L figures.
- **Source:** [Live #trading](https://www.youtube.com/watch?v=38dziYc02YA) [00:08]-[01:04]

## Retracement/Pullback (1)
### 1H Fibonacci golden zone (50-61.8%) retracement with lower-timeframe sweep entry
- **Style / TF:** intraday · 1h, 15m, 5m
- **Indicators / concepts:** Fibonacci retracement (0, 0.382, 0.5, 0.618, 0.786, 1), retracement/pullback, golden zone, liquidity sweep, double top/bottom, trap, higher-timeframe bias
- **Setup:** Take trend bias from the 1-hour chart. Draw Fib on the last clear swing wick to wick: downtrend from swing high to swing low; uptrend from swing low to swing high. Use default settings, disable levels above 1 and 0.236. Wait for price to retrace into 50%-61.8%.
- **Entry:** At the 50-61.8% zone shift to 5m (or 15m) and enter only on confirmation: liquidity sweep of the zone, double top/bottom, a trap, or a candle closing back below (for shorts) / above (for longs) the level after sweeping it. Example: crude oil 50% gave no support -> SL; then 61.8% was swept and the buy hit full target. Alternatively after HTF zone, wait for break of a level and FVG/price-action retest on 15m to buy.
- **Stop loss:** Not stated numerically; beyond the sweep/zone (examples visual).
- **Target:** Back toward the swing extreme (new low in downtrend / prior high in uptrend) or beyond.
- **Filters:** Skip 38.2% (approx 5-6 of 10 hit SL) and 78.6% (rare, about once a week). Use only on 1h (15m possible); lower timeframes are dominated by liquidity sweeps. Opportunities about once every 2-3 days per instrument; use multiple watchlists.
- **Testable:** True — On 1h detect last swing (pivot high/low). If downtrend: fib from swing_high to swing_low; zone=[low+0.5*(H-L), low+0.618*(H-L)]. On 5m: short when high enters/sweeps zone and a candle closes back below 0.5 (or below swept level); sl=above sweep high (or above 0.618/0.786); tp=swing_low. Mirror for longs.
- **Claimed:** 50-61.8% zone: roughly 3 of 10 trades hit SL; 38.2%: maybe 5-6 of 10 SL; 61.8% currently has the best win rate in his examples.
- **Source:** [Fibonacci Trading Strategy 2026 || Masterclass](https://www.youtube.com/watch?v=3gj7MbZ0vHs) [01:00]-[10:05], examples [10:05]-[14:07]

## Impulse Leg (1)
### Fibonacci 0.5-0.618 pullback after an impulse
- **Style / TF:** intraday · 
- **Indicators / concepts:** Fibonacci retracement (0, 0.382, 0.5, 0.618, 0.786, 1), impulse leg, retracement, 50-61.8% zone, rejection from zone
- **Setup:** A clear impulsive leg (swing low to swing high in the drawing). Fib drawn from the swing low (1.0) to the swing high (0).
- **Entry:** Trade when price retraces into the 0.5-0.618 band ('50-60' zone); speaker says the best rejection comes from this zone. Exact trigger candle not stated or shown.
- **Stop loss:** Not specified. Speaker only says stop-losses will still be hit in this zone, just less often. AI animation places a red box just below the 61.8% touch.
- **Target:** Not stated; AI animation shows a green box above toward / beyond the prior high.
- **Filters:** None stated. Speaker says it works in gold, crypto, Nifty, everywhere (XAUUSD, Bitcoin, NIFTY coins shown).
- **Testable:** True — Detect swing_low -> swing_high impulse; L50 = high - 0.5*(high-low), L618 = high - 0.618*(high-low); long when low <= L50 and close >= L618 (price in band, ideally a rejection candle closing back up). Stop and target are free parameters (e.g. below 0.786 or swing low; prior high) because the video does not state them.
- **Claimed:** Stop-losses still happen in the 50-60 zone but less often; roughly 2-3 out of 10 trades may hit SL (audio garbled at this point).
- **Source:** [Check the related video below for the full Fibonacci lesson](https://www.youtube.com/watch?v=4bk4aAYFV1U) [00:30]-[00:46]

## Bear Trap (1)
### Bear trap at daily support with close-above confirmation
- **Style / TF:** swing · 1d
- **Indicators / concepts:** horizontal support zone, bear trap, false breakdown, support zone, daily close confirmation
- **Setup:** Price declines into a well-defined daily support zone, pierces below it (false breakdown) and closes back inside/above it with a bullish candle (bear trap).
- **Entry:** Enter long only if the daily candle closes above 7350 (title); entry marked 'activated' 13 Oct 2021.
- **Stop loss:** SL 7180 (below the bear-trap candle low / support zone).
- **Target:** Not stated; green horizontal line near the prior swing high drawn as upper reference (value not legible).
- **Filters:** Daily close confirmation required.
- **Testable:** True — support = rolling_min(low, N) zone; if low[t] < support and close[t] > support (bear trap) then wait for daily close > trigger (high of trap candle / given level); long at close; stop = trap candle low; target = prior swing high.
- **Claimed:** None
- **Source:** [Swing Trade Idea || Trading Ultratech || Enter only if Daily Candle closes above 7350 ||BoomingBulls](https://www.youtube.com/watch?v=51UCtWoglLg) [00:00]-[00:13]

## Let Winners Run (1)
### Hold the winning short to its planned R:R instead of booking early
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** let winners run, risk-reward ratio, trade management
- **Setup:** An existing short position taken from the 'top' on Nasdaq with a defined stop and target already in place.
- **Entry:** Not specified (entry is a pre-existing discretionary short from the top; no reproducible trigger shown).
- **Stop loss:** Shown on the ticket as Stop 23.27 (0.08%), position amount 750, qty 10.
- **Target:** Hold to the planned target rather than booking small; ticket shows Risk/Reward Ratio 9.59, open P&L grew to about +4,464 USD versus the student's +1,000 early exit.
- **Filters:** Intraday Nasdaq session (around 19:00 on the chart).
- **Testable:** False — Entry trigger is not defined, so the setup cannot be reproduced from OHLCV; only the exit behaviour (hold to a fixed R:R target vs. early exit) is describable, not a complete system.
- **Claimed:** Student 'booked $1000'; on-screen open P&L on the held position reached ~+4,464 USD with displayed Risk/Reward Ratio 9.59.
- **Source:** [The Power of Holding a Winning Trade 📊 #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=586AUk1DdLw&t=8s) [00:08]

## N-Shape Pattern (1)
### N-shape breakout-retest long
- **Style / TF:** intraday · 1d, 5m
- **Indicators / concepts:** N-shape pattern, breakout, retest of broken resistance, higher low
- **Setup:** Daily chart: price has broken out above a consolidation base after a sell-off. 5m chart: a swing high forms, price pulls back to a higher low, then rallies and closes above the swing-high level (horizontal line).
- **Entry:** Drawn sketch shows price coming back down to touch the broken swing-high line from above and turning up; long position tool is placed at that retest of the line (around 20:25 on the 5m chart).
- **Stop loss:** Just below the broken level / retest low. Position tool first shows stop 0.53% away (R:R 1), then is tightened to about 0.20% (9.574 points) below entry.
- **Target:** Position tool target about 0.54% (25.6 points) above entry, i.e. displayed reward:risk about 2.68 after the stop was tightened. Target placed near the later swing high.
- **Filters:** Higher-timeframe (daily) breakout above a base is shown first; whether it is required is not stated without audio.
- **Testable:** True — On 5m bars: find swing high H (pivot), then swing low L > prior swing low, then close > H. Wait for a later bar with low <= H*(1+tol) and close > H -> enter long at close. Stop = min(retest low, H) - small buffer (~0.2%). Target = entry + 2.7 * (entry - stop) or prior high. Optional filter: daily close above recent consolidation high.
- **Claimed:** On-screen '$10000' caption near 'Breakout pe' at 00:01-00:03; meaning unclear without audio.
- **Source:** [Most beginners chase breakouts.](https://www.youtube.com/watch?v=5PSm_dRKEBs) [00:51]-[01:18]

## Trendline Breakout (1)
### Descending trendline breakout long (visual only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** trendline breakout, long position box
- **Setup:** Price below a descending trendline drawn across lower highs.
- **Entry:** Not stated; chart shows a long position box placed after price breaks above the trendline.
- **Stop loss:** Not legible; red risk area below entry.
- **Target:** Not legible; green reward box above entry.
- **Filters:** None shown.
- **Testable:** False — Untestable from frames: no timeframe, entry trigger, stop or target is readable. Would need a defined trendline-fit and breakout rule.
- **Claimed:** Title: booked loss initially but netted a total of $4,800.
- **Source:** [Booked loss initially but then netted a total of $4800 at the end!🎯 #trading](https://www.youtube.com/watch?v=5R7XWLGXs3A) [00:00]-[00:42]

## Liquidity Above Equal Highs (1)
### Liquidity sweep of equal highs + lower-high/lower-low sell (gold)
- **Style / TF:** intraday · unknown intraday (likely 1m-5m)
- **Indicators / concepts:** order-flow / DOM heatmap (bid liquidity), FVG zone, liquidity above equal highs, liquidity sweep, lower high, lower low, fair value gap, adding to winners, holding the trade
- **Setup:** Price makes a cluster of 2-3 highs (circled as liquidity); market then forms lower highs and lower lows below a marked horizontal zone (white rectangle) under those highs.
- **Entry:** Sell after the sweep of the high cluster once price returns below the horizontal zone and makes a lower high (exact trigger not legible). Add size when a bullish FVG (purple zone) below price breaks ('FVG to toot ... risk le liya').
- **Stop loss:** Fixed money stop: 'Simple 1,000 dollar ka stop loss laga dete hain'. Price level not shown.
- **Target:** No fixed target shown; position held through a large down-leg ('of holding') and profits booked manually ('Book the profits confirm').
- **Filters:** Order-flow heatmap showed a large resting bid at 4180.1-4180.3 (Vol ≈4-5 BID) that price moved through; exact use as filter not stated.
- **Testable:** False — Partially approximable: highs_cluster = >=2 swing highs within k*ATR; short when close < zone_low after a sweep (high > cluster_max then close back below) and last swing high < previous swing high; add when close < bullish FVG low; SL = fixed $ risk. Order-flow heatmap and discretionary exits not available in OHLCV.
- **Claimed:** '$64,000+ booked live on YouTube'; single account P&L shown rising to +$32,091; earlier positions +$7,575, +$3,436.
- **Source:** [Booked $64,000+ live on YouTube ✅](https://www.youtube.com/watch?v=5sYtXCzMaVY) [00:05]-[00:42]

## Trailing Stop Loss (1)
### EMA trailing stop for 24h markets (9 EMA normal, 21 EMA for bigger targets)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** EMA 9, EMA 21, trailing stop loss, pullback tolerance, risk-reward
- **Setup:** An open trade in a 24-hour market (forex, gold, crude oil) on the 5-minute chart.
- **Entry:** Not covered; video is about managing the exit.
- **Stop loss:** Trail the stop with the 9 EMA on 5m; if a big target / long hold is wanted, trail with the 21 EMA instead (gives more room for pullbacks). Exact trigger (touch vs close beyond EMA) not shown.
- **Target:** Target can be extended as the trailing stop moves up (animation: $25 target raised to $35); exit when the EMA trail is hit.
- **Filters:** Applies to 24-hour markets (forex/24H market caption); 'theta decay' shown struck out, implying it is not the concern there.
- **Testable:** True — For a long: stop = EMA(close,9) on 5m (or EMA 21 for 'big target' mode); exit when close < stop (assumption: close-based). Mirror for shorts. Compare 9 vs 21 EMA trailing on hold time and RR.
- **Claimed:** None
- **Source:** [How to Trail your Stop Loss in International Markets? #trading #forextrading](https://www.youtube.com/watch?v=6gQ0lq7U7Qs) [00:26]-[00:59]

## Trend Line Third Touch (1)
### Trend line 3rd touch + proven HTF FVG, LTF low-break short
- **Style / TF:** intraday · 1h, 15m, 5m
- **Indicators / concepts:** trend line third touch, lower highs, fair value gap, head and shoulders, break of low, retest
- **Setup:** On 1h, a descending trend line gets its 3rd touch (lower highs) AND price is at a higher-timeframe (min 15m/1h) bearish FVG that has already proven itself (price enters and gets rejected repeatedly without closing through). Two confirmations required.
- **Entry:** Drop to the small timeframe; after a head-and-shoulders-like structure, short when the low breaks (or on the retest, then on the next new low).
- **Stop loss:** Not specified (visual).
- **Target:** Not specified; reached quickly.
- **Filters:** Speaker says first-touch FVGs on small timeframes usually do not work; use only HTF FVGs that have proven to hold.
- **Testable:** True — 1h: fit line through 2 prior swing highs, flag 3rd touch; 1h bearish FVG with >=2 rejections (wick into gap, close below). 5m: short on close below last swing low; SL above recent swing high; TP 2R.
- **Claimed:** None
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [07:10]-[08:12]

## Fibonacci Retracement (1)
### Fibonacci 50/61.8 rejection short in bearish market (NIFTY)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fibonacci, Fibonacci retracement, zone, rejection candle, gap down
- **Setup:** Market bearish (e.g. opened lower / after a fall). Don't sell at the lows; don't buy pullbacks. Draw Fibonacci on the fall; only trade if price reaches the 50% or 61.8% zone (which also coincides with a marked zone).
- **Entry:** At the 50/61.8 zone, short (buy puts) after a 5m bearish rejection candle / doji, or a red candle close.
- **Stop loss:** Not specified (above zone implied).
- **Target:** Not specified; one example made ~3,100, another stopped out in sideways chop.
- **Filters:** Sideways low-volatility NIFTY caused losses; plan to use smaller timeframe, smaller stops and targets until volatility returns.
- **Testable:** True — Identify last swing high->low leg; zone = 0.5-0.618 retracement; when high enters zone and bar closes red with upper wick, short; SL above 0.786 or bar high; TP = swing low / 2R.
- **Claimed:** One win (~3,100), one loss in NIFTY that week.
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [09:12], [13:15]-[14:16]

## Second Top (1)
### Wait for second top; trade break of N-pattern either way
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** second top, N-pattern, breakout, order block
- **Setup:** Never short the first top; wait to see if a second top forms. When bias is bullish (order block support held, sniper entry earlier) and price makes a new high with an N-shape followed by a confusing red candle.
- **Entry:** Instead of predicting, draw a buy line above the high and a sell line below the low of the last green candle; take whichever breaks (example: buy on breakout).
- **Stop loss:** Not specified.
- **Target:** Not specified; such breakouts after N-pattern said to be usually very successful.
- **Filters:** Bias bullish from order block.
- **Testable:** True — OCO: buy stop above recent high, sell stop below low of last green candle; cancel other on fill; SL = opposite line.
- **Claimed:** Speaker: breakouts like this are usually very successful.
- **Source:** [Best Trading Setups This Week || Trade Logic Series](https://www.youtube.com/watch?v=6npzNWbL9CY) [09:12]-[11:14]

## Support / Demand Zone (1)
### Swing long from support zone with three targets and one-third scale-outs (NIFTY / TCS)
- **Style / TF:** swing · 15m, 1h
- **Indicators / concepts:** one moving average line visible on the NIFTY chart (period not legible), support / demand zone, long position tool, Target 1 / Target 2 / Target 3, partial profit booking in thirds
- **Setup:** Price returns to a purple/magenta horizontal support band; Telegram text for TCS says it is taking support from a very important area and bullish momentum may come.
- **Entry:** Long position tool starts at the top edge of the support band as price lifts off it. NIFTY entry marker is date-labelled 'Tue 11 Nov '25 14:15'.
- **Stop loss:** Red box of the position tool extends below the support band (price not legible).
- **Target:** Three dotted horizontal lines labelled TARGET 1, TARGET 2, TARGET 3. Channel messages: at Target 2 'book next 1/3rd of your profits', then a later message to exit the remaining quantity. TCS message: 4.50%+ move running, heading towards Target 1.
- **Filters:** None visible.
- **Testable:** False — Zone and entry are discretionary drawings, so not codable from the video. Exit logic is codable: split position into thirds, close 1/3 at each of T1, T2, T3 (or exit remainder on a manual signal).
- **Claimed:** Messages on screen: NIFTY swing 220-230+ points running with Target 2 hit; TCS swing 4.50%+ move running. Broker positions screen: TCS DEC FUT qty 1925 avg 2,951.62 LTP 3,155.40 = +3,92,280.00; total P&L +9,90,922.50.
- **Source:** [#trading is Hard ; but Keep Going 💪🏻](https://www.youtube.com/watch?v=7foSFGDtIOI) [01:04]-[01:38]

## Support Zone From Previous Day'S Range (1)
### BankNifty support-zone retest then 5m level/consolidation breakout - buy CE
- **Style / TF:** intraday · 1d, 15m, 5m
- **Indicators / concepts:** none (price action only), TradingView long position tool, support zone from previous day's range, retest and reversal, break of prior swing level, consolidation box breakout, option buying (next-week slightly OTM CE)
- **Setup:** Daily chart in an uptrend (rally from about 39000 in March to about 43600). On the 15m chart mark a support zone (about 43360-43380) at the base of the previous session's range. Next morning price dips into the zone and rejects it (lows about 43350-43360 around 09:20-09:45 on 12 May). A dashed horizontal level is drawn at 43509.35 at the prior afternoon's swing.
- **Entry:** Entry 1: 5m candle closes back above the dashed level 43509.35 (10:30-10:35 candle); long position tool entry 43549.80. Entry 2 (re-entry/add): price consolidates between about 43497 and 43565 from 10:30 to 12:30 (purple box); buy when a 5m candle breaks above the box (12:35 candle), tool entry 43581.75. Instrument bought: BANKNIFTY 18th May 43700 CE.
- **Stop loss:** Entry 1: 43461.55 (88.25 points, 0.20%), below the breakout candle/swing low. Entry 2: about 43493 (below the consolidation box; tool first showed a 60.20-point stop, final red label 43493.20).
- **Target:** Entry 1: first drawn at 64.85 points (RR 0.73) then extended to 43720.60 (170.80 points, 0.39%), Risk/Reward Ratio 1.94. Entry 2: first 63.55 points then extended to about 43718-43725 (130.95 points, 0.30%), Risk/Reward Ratio 1.48. Index reached about 43731 at 13:47 and the option was sold at about 296.80-299.15.
- **Filters:** Trade in the direction of the daily trend; wait for the retest of the marked zone before looking for the breakout; entries shown between 10:30 and 12:35, exit about 13:48.
- **Testable:** True — Approximation (zone is hand-drawn): support = prior day's first-hour range low / prior day's breakout base; if today's low touches support +/- 0.1% and a 5m close then exceeds the previous afternoon's last swing high -> long, stop = low of breakout candle or last swing low (~0.2%), target = 2*risk. Add-on: if price then ranges for >= 12 bars within ~0.15% and a 5m bar closes above range high -> long, stop = range low, target = prior target. Index-only backtest; option P&L needs option data.
- **Claimed:** No win-rate claim. Observed: bought 43700 CE at 204.55 x 1150 qty, P&L +1,06,083.75 at LTP 296.80; final +1,06,175 after last 250 qty sold at 299.15 (about +45% on premium).
- **Source:** [Live Trading || Bank Nifty Options || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=7SYTLij61Sg) [01:07]-[06:21]

## Descending Trendline Breakout (1)
### BTC 1H trendline break + consolidation-box breakout long
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** descending trendline breakout, consolidation range breakout, horizontal level
- **Setup:** On BTCUSD 1H, price breaks above a drawn descending trendline, then consolidates sideways under a small horizontal box (~62,100-62,200) marked on the chart.
- **Entry:** Long position entry price shown as 62,346, which sits just above the marked consolidation box (inferred from the position screen and chart; the exact trigger is not stated on screen).
- **Stop loss:** Stop loss shown on the bracket order as 61,506.5, below the consolidation lows (~61,600).
- **Target:** No take-profit set (Take Profit field shows '-'). Position closed fully at market around 65,451 after the move through the green level at 64,077.65; implied reward about 3.7x the risk (computed from shown numbers, not stated).
- **Filters:** None visible.
- **Testable:** True — 1H bars: detect descending trendline (pivot highs) break; then define range high/low of the next N bars of consolidation; enter long on close above range high; stop below range low; exit discretionary (e.g., trail or fixed R multiple) since no rule is shown.
- **Claimed:** Title claims '7 Lakhs ++' booked; screen shows unrealised PnL 9,326.15 USDT, ROE 127.38%, and realised PnL notifications of 3,526.12, 2,471.16 and 1,403.45 USDT on partial fills.
- **Source:** [Booked 7 Lakhs ++ || BTC Breakout || BoomingBulls || Anish Singh Thakur || Shared already with you](https://www.youtube.com/watch?v=8HF4zGcc-J8) [00:00]-[00:25]

## Multiple Liquidity Sweeps (1)
### Gold 15m-trend long after retracement (Gold Trade Logic, 4 Feb)
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** multiple liquidity sweeps, retracement, bullish candle confirmation, demand zone
- **Setup:** Telegram: market trading in uptrend on the 15-minute timeframe; market opened and started going up since morning; waited patiently and price gave some retracement. Chart caption: '...per setup - Multiple Liquidity Sweeps' with a blue demand zone below.
- **Entry:** Entered on a good bullish candle confirmation after the retracement/sweep.
- **Stop loss:** Below the demand zone / sweep low (not readable exactly).
- **Target:** 'Target smashed smoothly', 170+ pips up after entry; first target post says book some profits and make trade risk free.
- **Filters:** 15m uptrend.
- **Testable:** True — 15m trend up (higher highs/lows or close > EMA); on 5m wait for pullback that takes out at least 2 prior swing lows (liquidity sweeps), then bullish candle closing back above the last swept low -> long; SL below sweep low; partial at 1R, move SL to BE.
- **Claimed:** 170+ pips (Telegram).
- **Source:** [Trading Strategies That Worked this week! || Trade Logic Series](https://www.youtube.com/watch?v=8RxACTMqpkM) [07:00]-[07:19]

## Pdl Retest (1)
### NIFTY 15m short on PDL retest under descending trendline
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** previous day low (PDL), descending trendline, PDL retest, break and retest, trendline resistance
- **Setup:** Price broke below PDL, made a low, then rallied back to the PDL zone which lines up below a descending trendline.
- **Entry:** Short on rejection at PDL zone (red/bearish candle at the zone).
- **Stop loss:** Above PDL zone / trendline (red box).
- **Target:** Target 1 and Target 2 marked below; Telegram 'TARGET 1 HIT - book some partial profits and shift SL to breakeven'.
- **Filters:** None readable.
- **Testable:** True — pdl = prior session low; if price closed below pdl earlier in session and later high >= pdl and close < pdl with bearish candle -> short; SL = max(high, pdl)+buffer; T1 = 1R, T2 = 2R. Trendline filter omitted.
- **Claimed:** None
- **Source:** [Trading Strategies That Worked this week! || Trade Logic Series](https://www.youtube.com/watch?v=8RxACTMqpkM) [04:30]-[05:34]

## Supply Zone Breakdown (1)
### Zone trades with T1/T2/T3 (Adani Ports, NIFTY 1m, Tata Steel)
- **Style / TF:** intraday · 1m, 3m, 15m
- **Indicators / concepts:** horizontal zones, supply zone breakdown, demand zone reaction, multiple targets
- **Setup:** Adani Ports 3m: price breaks down through a purple zone; NIFTY 1m: demand zone with circled reaction points; Tata Steel 15m: purple support zone, higher low.
- **Entry:** Adani: short below zone; NIFTY: long ~24,900 above zone; Tata Steel: long after bullish breakout candle from range.
- **Stop loss:** Beyond the zone (red box).
- **Target:** Two or three targets marked (TARGET 1/2/3).
- **Filters:** None readable.
- **Testable:** False — Zones are discretionary drawings.
- **Claimed:** Adani Ports Feb 1540 PE position +18,372 (screenshot); Tata Steel Feb fut position +53,030 (screenshot).
- **Source:** [Trading Strategies That Worked this week! || Trade Logic Series](https://www.youtube.com/watch?v=8RxACTMqpkM) [00:51]-[01:52], [03:16]-[03:51], [06:15]-[06:55]

## Dynamic Support (1)
### VWAP break and retest (dynamic support/resistance)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** VWAP, volume, dynamic support, dynamic resistance, breakout, retest, confirmation
- **Setup:** Bullish: price breaks above VWAP and holds or retests it, so VWAP acts as dynamic support. Bearish: price breaks below VWAP and holds or retests it, so VWAP acts as dynamic resistance.
- **Entry:** Speech [00:37-00:43]: breakout comes, retest comes, buy; breakdown comes, retest comes, sell. Handout adds: look for bullish (bearish) confirmation before considering a buy (sell). Confirmation candle type not specified.
- **Stop loss:** Not stated.
- **Target:** Not stated for this method.
- **Filters:** Speaker says VWAP should be used along with volume and price action; no explicit volume threshold given.
- **Testable:** True — Session VWAP = cumsum(typical_price*volume)/cumsum(volume), typical_price=(H+L+C)/3, reset daily. Long: close crosses above VWAP, then within N bars low touches VWAP (low <= VWAP*(1+tol)) and close > VWAP and close > open (confirmation proxy). Short is the mirror. Stop/target must be parameterised because none is given.
- **Claimed:** None
- **Source:** [Check the related video below for the full VWAP strategy](https://www.youtube.com/watch?v=8UGQcAVWQ3Y&t=37s) [00:37]

## Itm (1)
### Beginner ITM-only option buying (strike selection rule)
- **Style / TF:** intraday · 
- **Indicators / concepts:** ITM, ATM, OTM, strike selection, option buying, expiry day
- **Setup:** Beginner trading NIFTY options. Example shown: Nifty spot 24,211 on 21 July (Tuesday).
- **Entry:** Buy an In-The-Money option: on the Tuesday example, about 200 points ITM (24,000 CE with spot at 24,211). Captions suggest 200 ITM on that day and about 100 ITM on other days. Direction/trigger for the trade is not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Avoid ATM ('Ignore') and OTM ('Risky'). Distance ITM appears to depend on the day (Tuesday circled = +200 ITM; other days ~100 ITM per caption).
- **Testable:** False — Only a strike-selection rule; needs option chain data and a separate direction signal. strike = floor_to_strike(spot - 200) for calls on Tuesday (else spot - 100). Not testable from OHLCV alone.
- **Claimed:** Caption: with OTM a big move occasionally makes big money but mostly you will lose; OTM can take the balance to zero.
- **Source:** [Day 76: ITM, ATM And OTM Explained For Beginners](https://www.youtube.com/watch?v=9hJ1aDIE3oM) [00:10]-[01:30]

## Horizontal Levels (1)
### BTC / Nasdaq short with high-RR target (shown, not explained)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** horizontal levels, risk-reward ratio, partial take-profits
- **Setup:** Sell entries after a rally into a horizontal level / swing high (red/orange lines drawn above price); no rule stated.
- **Entry:** Short positions shown already open; entry trigger not shown.
- **Stop loss:** Red risk zone above entry on the position tool (just above recent swing high); exact rule not stated.
- **Target:** BTC: single target with RR 8.38 (target 68,490). Nasdaq: multiple TP orders stacked below (e.g. -20 lots each at several prices), final target near the drawn blue line.
- **Filters:** None stated.
- **Testable:** False — Not testable: entry criteria are not shown, only outcomes of discretionary trades.
- **Claimed:** Overlay text: '$1,50,000+ booked live on YouTube', '$1,30,000+ booked in BTC', '$10,000+ booked in Nasdaq'.
- **Source:** [$1,50,000+ booked live on YouTube🚀 #trading #gold #btc](https://www.youtube.com/watch?v=9IeuOz-JNrI) [00:00]-[01:05]

## On-Neck (1)
### On-Neck pattern
- **Style / TF:** swing · 
- **Indicators / concepts:** On-Neck, gap down, candlestick pattern
- **Setup:** Not shown (no trend context or bullish/bearish implication in frames).
- **Entry:** Not shown. Pattern: bar1 bearish; bar2 much shorter bullish, opens below bar1's close (gap down) and closes at or near bar1's close.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — c1 = close[1] < open[1]; c2 = close > open and body < s*body[1] and open < close[1] and abs(close - close[1]) <= tol*range[1]; signal = c1 and c2 (s, tol undefined; signal direction not stated)
- **Claimed:** None
- **Source:** [On-Neck Pattern Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=9ISAxgXv8SI) [00:02]-[00:13]

## Lower High (1)
### 5m lower high + 1m doji then aggressive sell (BTC)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** lower high, doji, momentum
- **Setup:** BTC makes a good lower high on 5m (in sync with NASDAQ weakness).
- **Entry:** On 1m: fast momentum, a doji, then an aggressive sell candle -> short.
- **Stop loss:** Not stated.
- **Target:** Multiple take-profits (TP1, TP2, TP3) placed at different levels and left to hit automatically.
- **Filters:** Correlated move with NASDAQ.
- **Testable:** True — 5m swing high lower than prior swing high; on 1m after doji (body<0.1 range) a bearish bar with range > 2x ATR(1m) -> short; scale out at 1R/2R/3R.
- **Claimed:** Claimed ~$130,000 profit on 200 lots (self-reported).
- **Source:** [Psychology Behind My $1,50,000+ Bitcoin & NASDAQ Trade.](https://www.youtube.com/watch?v=9sfHLfRgnZM) [08:09]-[10:12]

## Descending Channel / Bull Flag (1)
### Gold descending-channel breakout, buy the new high after a tight consolidation
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** descending channel / bull flag, channel breakout, tight consolidation, break of consolidation high (new high), long position tool with fixed stop and RR target
- **Setup:** As drawn on screen: after an up-move, gold pulls back inside a downward-sloping parallel channel; price then breaks out above the channel and moves sideways in a few small candles capped by a short horizontal line. The Telegram posts shown read 'Gold Bullish' and 'Trade on breakout'.
- **Entry:** Buy when price breaks above the horizontal line marking the top of the small consolidation that forms after the channel breakout (Telegram post shown: 'Enter on a New High !!'). The long-position tool is anchored at that line.
- **Stop loss:** Below the consolidation; the position tool shows 'Stop: 3.554 (0.071%)', i.e. about 3.55 gold points below entry.
- **Target:** Position tool first shows 'Target: 11.773 (0.234%)' with Risk/Reward Ratio 3.31; it is then stretched to 'Target: 22.959 (0.456%)' (about 6.5R by arithmetic) up to the top of the rally. The closed account history shows exits about 10 points above entry (5,039.x -> 5,049.49).
- **Filters:** None written on screen. Chart date label shows Mon 09 Feb 26 around 20:58 (chart time) at the entry candle.
- **Testable:** True — On 1m XAUUSD: detect pullback of N bars with falling highs and lows (regression slope of highs and lows < 0, roughly parallel) after an up-leg; breakout = close > upper channel line; then require K (3-8) small-range bars (range < 0.5*ATR) forming a box; entry = buy stop at box high; sl = box low (about 3.5 points in the example); tp1 = entry + 3.3*(entry - sl); optional tp2 = entry + 6.5*(entry - sl). Channel detection is an approximation of a hand-drawn channel.
- **Claimed:** Overlays: '$105,000+ in last 24 hours' and '₹1 CRORE withdrawn in last 24 hours'. No win rate shown.
- **Source:** [1 Crore++ profits in the last 24 hours 🚀Happy Monday Everyone🤝#LiveTrading #boomingbulls](https://www.youtube.com/watch?v=9VIR1Lixas0) [00:53]-[01:29]

## Short Position (1)
### Short on USOil with fixed stop and two take-profit targets (illustrated only)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** short position, stop-loss zone, multiple take-profit targets, risk-reward
- **Setup:** Not stated on screen; a short is already drawn on a USOil 15m chart during a downward move.
- **Entry:** Shown only as a magenta/pink horizontal entry band on the long/short position tool; no entry trigger criteria displayed.
- **Stop loss:** Red shaded box drawn above the entry band (stop-loss zone).
- **Target:** Two teal/green target boxes below entry labelled 'TARGET 1' and 'TARGET 2'; price falls into both.
- **Filters:** None shown.
- **Testable:** False — Cannot code: no entry condition, exact prices, stop or target distances are visible. Only a generic short-with-two-targets illustration is shown.
- **Claimed:** No explicit win-rate or profit figure visible; trade visually reaches both targets.
- **Source:** [Action Filled Live Trading on Tuesday🚀📈 #trading](https://www.youtube.com/watch?v=_Q22fAZBjVY) [01:10-01:51]

## Horizontal Resistance Turned Support (1)
### Gold 5m breakout-and-hold above prior intraday swing high (long)
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** horizontal resistance turned support, breakout, pullback / consolidation above broken level, fixed risk-reward position tool, partial targets TP1 / TP2
- **Setup:** As shown: gold in an intraday uptrend makes a swing high (about 17:00 on the chart), pulls back, then rallies and breaks above that swing high; a horizontal line is drawn at the old high (about 4,760.77). Price then holds above the line and forms a small consolidation (boxed at roughly 4,762.6-4,773.4).
- **Entry:** Long near the top of the consolidation as price pushes up again: position tool entry about 4,773.60 at about 20:53 chart time (inferred from the tool; the exact trigger is not visible).
- **Stop loss:** Below the consolidation and at/just under the broken horizontal level: stop tag about 4,762.71 in early frames and about 4,760.82-4,760.90 later (tool reads 'Stop: 12.703 (0.266%)').
- **Target:** Tool target 4,795.38 ('Target: 21.779 (0.456%)'), risk/reward ratio 1.71. Result frames label two lines TP1 and TP2; price reaches TP1 while TP2 is above it.
- **Filters:** None visible. Trade taken in the evening session of the chart clock (about 20:50-21:20, exchange time zone label looks like UTC+5:30).
- **Testable:** True — On 5m gold: H = most recent confirmed swing high (pivot high over N bars). When close > H, start watching. Require price to stay above H for k bars forming a range R (high Rh, low Rl >= H). Enter long on break of Rh. Stop = H minus small buffer (about 0.27% below entry in the example). Target = entry + 1.71 * (entry - stop); optionally scale out at a first target. N, k and buffer are not stated and must be optimised.
- **Claimed:** On-screen banner: '$12,000 BOOKED - LIVE ON YOUTUBE FROM BALI' for this single trade; no win-rate claim visible.
- **Source:** [$12,000 profit in Gold 💰✨Caught another beautiful move in the market! 🚀 #trading](https://www.youtube.com/watch?v=_tBmN3Cn7Yc) [00:09]-[00:39]

## Stop Loss Order (1)
### Stop loss at support for a long stock position
- **Style / TF:** swing · 
- **Indicators / concepts:** stop loss order, support level, capped loss
- **Setup:** You have bought a stock and there is an identifiable support level below the entry.
- **Entry:** Buy the stock (no specific trigger given).
- **Stop loss:** Place the stop-loss order at the support level (hand gesture shows it below the buy point).
- **Target:** Not stated.
- **Filters:** None stated.
- **Testable:** False — Only a stop-placement rule; could be coded as stop = recent swing low/support, but no entry or exit is defined.
- **Claimed:** None
- **Source:** [What is a Stop Loss? || Anish Singh Thakur || Booming Bulls #shorts](https://www.youtube.com/watch?v=_Xm8fIBDiRU) [00:05-00:10]

## Over-Extension (1)
### Breakout-pullback buy after over-extended sell-off
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** over-extension, breakout, pullback, fair value gap, breakeven
- **Setup:** Market over-extended to the downside, broke all levels (news of 'gold crashing'). Then gave an upside breakout and a pullback.
- **Entry:** Buy when price goes above the marked level after the pullback.
- **Stop loss:** Tightened stop but kept it below the bullish fair value gap near entry.
- **Target:** Target hit; speaker notes breakeven was nearly hit and breakeven should be given some space.
- **Filters:** None stated.
- **Testable:** False — Levels and FVG are visual; 'over-extended' not quantified.
- **Claimed:** ~$6,000 profit claimed on this trade.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s) [08:10]-[09:11]

## Previous Day Support (1)
### NIFTY reversal at previous-day support / opening range (break of opening candle high)
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** previous day support, opening range, reversal
- **Setup:** Price falls directly to the previous day's support / opening range area and forms a good bullish candle.
- **Entry:** Buy when the high of the (opening) candle is broken.
- **Stop loss:** Below the reversal candle (stop was slightly tight; got pressured).
- **Target:** Target hit; one trade then stop for the day.
- **Filters:** No overtrading: one trade, day finished.
- **Testable:** True — If price reaches prior day's low/opening-range low and prints bullish candle, buy stop above its high; SL below its low; TP fixed R.
- **Claimed:** None
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=a2I5lOYiV4s&t=735s) [12:15]

## Fair Value Gap (Fvg) (1)
### Buy gold at FVG above round-number support, pyramid toward next round number
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** fair value gap (FVG), order block (OB++), liquidity, round number support/resistance, pyramiding
- **Setup:** Gold in an uptrend near all-time highs; price pulls back into a fair value gap that sits on a round-number support ($4800) with an order block ('OB++') beneath a liquidity level; next round number ($5000) used as objective.
- **Entry:** Main long entry shown at 4822.703 (near $4800 FVG/round-number zone); a second 'pyramid' long added at 4939.536 in the same direction as price continued up.
- **Stop loss:** Very tight stops just below entry: main SL 4817.901 (~5 points), pyramid SL 4937.669 (~2 points).
- **Target:** Take-profit near the $5000 round number: main TP 4998.771, pyramid TP 4998.664. Labelled on screen as 1:4 RRR (main) and 1:5 RRR (pyramid). Text says 'All Targets Smashed with a Gap up opening'.
- **Filters:** Round-number levels ($4800, $5000); note 'Market Closed on Friday' shown as context for a gap-up.
- **Testable:** False — FVG and order-block identification plus discretionary round-number levels are codable in principle, but the exact entry/SL/TP values are discretionary and not given as a repeatable rule; only a one-off example is shown, so it cannot be back-tested as stated.
- **Claimed:** On-screen: main position +5 520.71 (4.09%); total 'Profit 9 215.40', balance 7 000 -> 16 215.40; 'Main Entry: 1:4 RRR', 'Pyramid Entry: 1:5 RRR'.
- **Source:** [Gold #trading again all time high](https://www.youtube.com/watch?v=abni3Xpde0I) [00:12]-[02:04]

## Stop-Loss Placement (1)
### Place stop-loss using the underlying chart, not the option premium chart
- **Style / TF:** intraday · 
- **Indicators / concepts:** stop-loss placement, stop-loss hunting, theta decay, option premium chart vs underlying
- **Setup:** Trading options; stop-loss repeatedly hit just before price reverses toward the target (diagram 00:11-00:15).
- **Entry:** Not shown.
- **Stop loss:** Only visible guidance: 'Stop looking at the option chart' (00:42-00:47). The exact rule for where to place the stop is not shown on screen.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** False — Not codable from frames: the stop-placement rule itself is not stated on screen; it is only implied that stops should be based on something other than the option premium chart (glitched caption 'Follow the ...' unreadable).
- **Claimed:** None
- **Source:** [How to avoid Stop Loss in Option Trading? || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=AfBRwZes5GY) [00:11]-[00:54]

## Bearish Flag (1)
### Bearish flag and pole breakdown short
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** parallel channel (flag), bearish flag, pole, continuation pattern, breakout below channel
- **Setup:** A sharp, mostly red impulsive decline (pole) followed by a shallow upward-sloping parallel channel consolidation (flag).
- **Entry:** Short when a candle breaks below the flag's lower trendline ('Breakout Entry Activated').
- **Stop loss:** Position box places stop above the breakout area, near the flag's upper line/recent high (exact rule not stated).
- **Target:** Target box below entry, visually about twice the stop distance (approx 1:2, estimated from the drawing); labelled 'TARGET HIT'.
- **Filters:** Timeframe 15 minutes shown; no other filters visible.
- **Testable:** True — pole = N-bar drop with return < -k*ATR and mostly red bars; flag = next M bars with positive linear-regression slope and retracement < 50% of pole, fit parallel channel to highs/lows; short when close < lower channel line; SL = flag high (or upper line); TP = entry - 2*(SL-entry).
- **Claimed:** Single example shown hitting target.
- **Source:** [Bearish Flag & Pole Pattern || Chart Patterns || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=aJVt1wOVa74) [00:02]-[00:26]

## Option Moneyness (1)
### Beginner option strike selection: ITM only
- **Style / TF:** intraday · 
- **Indicators / concepts:** option moneyness, ITM vs ATM/OTM
- **Setup:** Applies to beginner option traders (caption 00:05).
- **Entry:** Never buy/trade OTM or ATM strikes; always trade in-the-money (ITM) options.
- **Stop loss:** Not shown on screen.
- **Target:** Not shown on screen.
- **Filters:** Beginners only; experienced traders told to continue their own approach.
- **Testable:** False — Strike-selection rule for options; needs option chain data, not underlying OHLCV. No entry trigger or exit given.
- **Claimed:** None
- **Source:** [2 Tips for Beginners in Options || Booming Bulls || Anish Singh Thakur #shorts](https://www.youtube.com/watch?v=AXCUy9EWMx0&t=7s) [00:07]

## Horizontal Support/Resistance Levels (1)
### XAUUSD 1m long breakout near drawn level (as shown on chart)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** horizontal support/resistance levels, breakout, fixed-risk position tool
- **Setup:** Gold in a strong intraday up-move; horizontal levels drawn on 5m chart around the recent highs/consolidation (visual only).
- **Entry:** Long entries placed on 1m chart as price pushes up through/near a drawn horizontal level (exact trigger not stated on screen).
- **Stop loss:** Below entry, near a lower drawn level/recent swing low; position-tool risk amount 750 in each trade shown (stop distances seen: ~3.41, ~8.10, ~8.66 points).
- **Target:** Above recent high; targets shown ~2.87, ~12.04 and ~13.43 points; RR values shown ~0.35, ~1.55, ~3.53; closed trade RR ~3.36.
- **Filters:** None visible.
- **Testable:** False — Levels are hand-drawn and the entry trigger is not stated; cannot be coded from OHLCV without audio. Possible proxy: 1m close above prior 5m consolidation high, stop below last swing low, fixed currency risk.
- **Claimed:** Caption '$8000+ Booked Live on YouTube!' (claim, not verified).
- **Source:** [Learning filled Live Trading on YouTube! 🚀🎯 #trading #forextrading](https://www.youtube.com/watch?v=AzC2B3BzdeY) [00:08]-[00:25]

## Inside Candles (1)
### DJI 5m two-candle inside range breakout toward marked high
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** inside candles, range breakout, marked prior high as target, rule validity / skip trade, candle colour confirmation
- **Setup:** Dow Jones (DJI) 5m in an up-move after a pullback; a prior spike high is marked as a level ('mark kar lo'). Two candles form inside the range of a preceding candle ('2 candle andar aa gayi').
- **Entry:** Buy when price breaks out of the 2-candle inside range ('breakout de diya'); dashed lines are drawn at the range high and low.
- **Stop loss:** Below the range low / structure low (examples: stop 47.39 pts (0.11%); earlier example 91.71 pts (0.22%)).
- **Target:** Previously marked high. Examples shown: target 91.71 pts with RR 1.94; target 113.77 pts (0.27%) with RR 2.4 ('1:2.4 mil gaya, 1:1.5 nahi'). Caption 'minimum to minimum' suggests a minimum RR requirement (value not confirmed).
- **Filters:** Trade only if the rules stay valid: a sell setup requires a red confirmation candle (no red candle -> no trade); a setup with too large a wick was skipped ('wick nikal gayi... zyada hai?', 'Trade skipped').
- **Testable:** False — Approximation: on 5m DJI, mother bar M; next 2 bars have high<=M.high and low>=M.low; long when a later bar closes above M.high; SL = M.low; TP = most recent marked swing high above, take only if (TP-entry)/(entry-SL) >= ~1.5. Exact mother-bar definition, session timing and wick-size rule are not shown, so not reliably codable yet.
- **Claimed:** Example trade booked profit at RR 2.4 (Closed P&L 113.77 pts, qty 2110). Another example RR 1.94.
- **Source:** [Day 38: Trade Only When The Rules Stay Valid 📊](https://www.youtube.com/watch?v=bbZ3GSRzTxI) [00:26]-[00:46]

## Session Timing (1)
### Trade Forex during high-volume session windows (London / NY overlap)
- **Style / TF:** intraday · 5m, 15m, 1h
- **Indicators / concepts:** session timing, volatility, liquidity, London-NY overlap
- **Setup:** Forex/USD pairs; restrict trading to active sessions rather than the full 24h.
- **Entry:** Not specified as a precise trigger; guidance is to trade during London (from 1:30 PM IST) and New York (from 6:30 PM IST) sessions, best around the 10:30 PM IST London-NY overlap.
- **Stop loss:** not stated
- **Target:** not stated
- **Filters:** Time-of-day filter (IST): Asian until 2:30 PM = low volatility/beginner; London from 1:30 PM = max volume; NY 6:30 PM-3:30 AM = high volatility + US news; best = ~10:30 PM overlap.
- **Testable:** True — Only as a session filter: tag each bar by IST hour; compare realized volatility / returns across Asian vs London vs NY vs overlap windows to test the claim that volatility/volume concentrate in London and the London-NY overlap. No entry/stop/target rule to backtest directly.
- **Claimed:** Claim that maximum volume and best trading opportunity occur in the London session and the ~10:30 PM IST London-NY overlap; no numbers.
- **Source:** [The Forex market runs 24 hours a day, but money is not made 24 hours a day](https://www.youtube.com/watch?v=bLtSW3KJkEc) [00:13]-[01:05]

## Marubozu (1)
### White Marubozu after downtrend
- **Style / TF:** swing · 
- **Indicators / concepts:** marubozu, bullish reversal
- **Setup:** Downtrend in progress (text: formed after a downtrend).
- **Entry:** Not shown. Pattern per diagram: one tall green candle with no upper or lower wick.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Must form after a downtrend (definition not shown).
- **Testable:** True — downtrend = e.g. close[1] < close[1+N]; body = close-open > 0; (high-close) <= tol*body and (open-low) <= tol*body; body large vs recent average (threshold chosen by tester). Signal = downtrend and marubozu (bullish).
- **Claimed:** None
- **Source:** [White Marubozu Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=bo0rb4pBXYY) [00:02-00:13]

## Long Buildup (1)
### Long buildup vs short covering classification (price + OI)
- **Style / TF:** intraday · 
- **Indicators / concepts:** Open Interest, long buildup, short covering, open interest
- **Setup:** Price rising in an index (NIFTY/BANKNIFTY) or stock.
- **Entry:** No explicit entry rule shown. Classification only: price up + OI up = long buildup (fresh buying, new buyers entering); price up because short sellers buy back to close = short covering (price can run up fast).
- **Stop loss:** Not stated in frames.
- **Target:** Not stated in frames.
- **Filters:** None shown.
- **Testable:** False — Needs open-interest data, not available in OHLCV alone. With OI: long_buildup = close > prev_close and oi > prev_oi. The OI behaviour for short covering is not shown on screen, so that side cannot be coded from the frames.
- **Claimed:** None
- **Source:** [Short Covering vs Long Buildup Explained | Open Interest (OI) Made Simple](https://www.youtube.com/watch?v=br6ladwbX-I) [00:10]-[00:36]

## Large Resting Limit Orders As Resistance (1)
### Gold short below heatmap resistance with trailed stop
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** liquidity heatmap, footprint / delta bars, volume, large resting limit orders as resistance, order flow, trailing stop to breakeven
- **Setup:** Visually: price trading below a thick red heatmap band (large ask liquidity) around 4194-4197 and below an orange horizontal level; footprint candles with delta numbers shown (e.g. +190, -25, -34) around 8:35-8:41 PM.
- **Entry:** Sell XAUUSD at ~4,165.356 (120 lots across 2 positions); trigger not stated on screen.
- **Stop loss:** Stop initially around the orange level above entry, then moved to 4165.2 (near breakeven, +$1,872 locked), later 4163.3 (+$24,672 locked).
- **Target:** No take profit set ('Not set'); blue horizontal level near 4,153-4,154 appears to be the downside reference; managed by trailing stop.
- **Filters:** Evening session (around 20:00-23:00 IST on the chart clock). No explicit filters shown.
- **Testable:** False — Not testable from OHLCV: entry relies on discretionary reading of order-book heatmap and footprint delta, which need Level-2/tick data. Only the trailing-stop mechanic (move SL to breakeven after favourable move, then trail) is codeable.
- **Claimed:** Floating P/L shown rising to +$59,136 on 120 lots; '$24,000' overlay at start; withdrawal of 28,000 shown.
- **Source:** [#GoldTrading](https://www.youtube.com/watch?v=BvhN0UxgOUc) [00:05]-[02:13]

## Break And Retest (1)
### Break-retest candle-close short (1H)
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** break and retest, breakeven management
- **Setup:** Price breaks an important level on 1H and returns to retest it.
- **Entry:** Mark a big candle at the retest; sell when price closes below that candle.
- **Stop loss:** Not stated; moved to breakeven at 50% of target.
- **Target:** Not stated numerically.
- **Filters:** None
- **Testable:** True — level broken (close<level) then high>=level within N bars; trigger close<low of retest candle; be_move when price reaches entry-0.5*(entry-target)
- **Claimed:** Dow example stopped at breakeven (~$890 small loss).
- **Source:** [Gold Trading Plan This Week || Trade Logic Series](https://www.youtube.com/watch?v=bwDoe0lH0Dw) [02:02]-[03:02]

## Bull Trap (1)
### Bull trap / bear trap swing (stocks)
- **Style / TF:** swing · 1d
- **Indicators / concepts:** bull trap, bear trap, false breakdown
- **Setup:** Market gives a closing below support (breakdown).
- **Entry:** Buy if price comes back above the level (bear trap). Used on Reliance and HDFC futures.
- **Stop loss:** Not stated (Reliance came near SL but rule followed).
- **Target:** Not stated; Reliance booked at 378 points after Jio-IPO gap-up.
- **Filters:** None
- **Testable:** True — daily: close<support then later close>support -> buy; sl=below trap low (assumption not stated)
- **Claimed:** HDFC: ~₹4 lakh in 5 days on ₹10 lakh (5x futures leverage); swing earned ~4x the intraday losses.
- **Source:** [Gold Trading Plan This Week || Trade Logic Series](https://www.youtube.com/watch?v=bwDoe0lH0Dw) [07:06]-[08:08]

## Higher-Timeframe Support/Resistance (1)
### HTF range level reversal with engulfing candle (gold, 1m)
- **Style / TF:** scalping · 1m, higher TF (unspecified)
- **Indicators / concepts:** higher-timeframe support/resistance, range reversal, bullish engulfing, liquidity sweep of range low
- **Setup:** Mark the range high and low on a higher timeframe. Wait for price to return to one of those levels (example: drop into the range low, wicking slightly below).
- **Entry:** At the level, a bearish candle is followed by a bullish candle that closes above/engulfs it; then take the reversal trade (long at support; mirror short at resistance implied by the range graphic).
- **Stop loss:** Below the level / reversal low (red box under the level in example).
- **Target:** Toward the opposite side of the range; example target box roughly 2-3x the risk (RR not stated).
- **Filters:** Use on 1-minute timeframe per caption; levels from higher timeframe.
- **Testable:** True — htf_low/high = rolling N-bar low/high on 1h (or 15m); on 1m: if low <= htf_low*(1+tol) and prev candle bearish and curr close > prev open (bullish engulfing) -> long; SL = min(low of the two bars) - buffer; TP = 2R or htf_high. Mirror for shorts at htf_high.
- **Claimed:** None
- **Source:** [How to Trade GOLD? - Gold Trading Strategy  #trading](https://www.youtube.com/watch?v=C6j1zQCXbao) [00:09]-[00:34]

## Rising Three Methods (1)
### Rising Three Methods (bullish continuation)
- **Style / TF:** swing · 
- **Indicators / concepts:** rising three methods, bullish continuation, consolidation, candlestick pattern
- **Setup:** Prior uptrend (text says the pattern resumes the uptrend). Candle 1: large bullish candle. Candles 2-4: small-bodied bearish candles, each lower than the previous, contained within candle 1's range.
- **Entry:** Not stated. Pattern completes with candle 5: a strong bullish candle closing above candle 1's high (per diagram).
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — c1 bullish with large body; c2..c4 small bodies (e.g. < 0.5 * body1), mostly bearish, highs <= high1 and lows >= low1, successive lower closes; c5 bullish with close > high1. Signal long at c5 close; exits must be defined by the tester.
- **Claimed:** None
- **Source:** [Rising Three Methods Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=c9NoNB3E1JA) [00:02-00:13]

## Average True Range (1)
### ATR remaining-room check before entry (step 1 of 5)
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** ATR 24 (RMA smoothing), average true range, remaining range / room to move, entry filter
- **Setup:** Before taking an entry, find the asset's average range (ATR). Captions: Bitcoin moves $1000 in a day; compare with what it has already moved.
- **Entry:** Not shown. Only the filter is shown: if the average range is 50 and price has already moved 30, there is 20 of space left for the trade.
- **Stop loss:** Not shown in frames.
- **Target:** Not shown in frames; implied that the expected move is limited to the remaining ATR room.
- **Filters:** ATR on the chart timeframe; indicator length changed from default 14 to 24 on a 1h BTCUSD chart (RMA smoothing, 'wait for timeframe closes' ticked).
- **Testable:** True — atr = ATR(24) on 1h (or daily ATR); moved = abs(close - day_open) or (day_high - day_low); room = atr - moved; allow entry only if room > min_required (e.g. >= planned target distance). Thresholds not given in frames - must be chosen/optimised.
- **Claimed:** Caption says accuracy will improve a lot if these points are followed (no figures).
- **Source:** [Let's learn the 5 Steps to a Perfect entry! #trading](https://www.youtube.com/watch?v=CbHImtZ7VgE) [00:12]-[01:08]

## Broken Support Becomes Resistance (1)
### Short the retest of a broken intraday zone (shown, partly explained)
- **Style / TF:** intraday · 1d, intraday (exact TF not legible)
- **Indicators / concepts:** Volume, broken support becomes resistance, retest of breakdown zone, daily level context, scaling in
- **Setup:** Higher-timeframe levels marked on the daily chart ('Daily Time Frame Pe ... Levels Ko Mark'); intraday price breaks down below an orange zone with heavy volume and makes a low.
- **Entry:** Short when price pulls back up into the orange breakdown zone (position box starts at the zone); 5 lots then 5 more added.
- **Stop loss:** Just above the zone/recent swing high: 5.694 points (0.165%), risk amount 750.
- **Target:** Target 35.279 (1.025%) at the lower blue level; RR 6.2.
- **Filters:** Higher-timeframe daily level context shown first (exact filter not stated on screen).
- **Testable:** True — Candidate from visuals: zone = last intraday support broken with volume > k*avg volume; after breakdown, short when high >= zone_low and close < zone_high; stop = zone_high + buffer (~0.165%); target = entry - 6.2*risk or next lower swing low. Parameters not stated; verify with audio.
- **Claimed:** Overlays '$140,000+ BOOKED LIVE ON YOUTUBE', '1,17,000', '33,000 Hazaar Yahan', '1,00,000 Wahan'; P/L up to +115,606.
- **Source:** [Made $140,000+ trading GOLD!](https://www.youtube.com/watch?v=cDDe1bg0zNg) [00:26.5]-[00:43]

## Bullish Harami (1)
### Bullish Harami reversal
- **Style / TF:** swing · 
- **Indicators / concepts:** Bullish Harami, candlestick pattern, inside bar, downtrend, bullish reversal
- **Setup:** Pattern must form after a downtrend (caption).
- **Entry:** Not shown. Pattern as drawn: candle 1 tall red; candle 2 smaller green with body fully inside candle 1 body.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Downtrend context only; how the downtrend is measured is not shown.
- **Testable:** True — c1 = close[1] < open[1]; c2 = close > open and open > close[1] and close < open[1]; downtrend = close[2] < sma(close, n)[2] (n undefined); signal = c1 and c2 and downtrend -> bullish
- **Claimed:** None
- **Source:** [Bullish Harami Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=CJEdhwss7GM) [00:02]-[00:13]

## Price Action (1)
### Pure price action (member's claimed method)
- **Style / TF:** intraday · 
- **Indicators / concepts:** price action
- **Setup:** Not specified. Trader states he uses only price action and no indicators.
- **Entry:** Not specified.
- **Stop loss:** Not specified.
- **Target:** Not specified.
- **Filters:** Primarily trades XAUUSD, short-biased (68% shorts); ~107 trades/week, avg hold ~3h53m.
- **Testable:** False — No rules given; 'pure price action, no indicators' is not a codeable specification.
- **Claimed:** Win rate 55.6%, profit factor 1.44, average profit $439.77 vs average loss $381.85, biggest single trade +$3,419.5, deposit $8,588 -> withdrawal $24,793 ('3X of capital', '$24,000+'); account history profit 16,763.04 with -33,331.21 withdrawals.
- **Source:** [Real #trading stories !!](https://www.youtube.com/watch?v=cmh02czu0Bs) [00:34]-[02:10]

## Liquidity Grab (1)
### Liquidity grab above range resistance - short
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity grab, range resistance, false breakout, support and resistance
- **Setup:** Price trading in a range with a marked resistance band on top and support band below (as drawn on screen).
- **Entry:** After price spikes above the resistance band and closes back below it, sell (short box starts right after the spike).
- **Stop loss:** Just above the spike high (red box top above the wick).
- **Target:** Toward the lower part of the range / support area (green box extends well below entry; visually larger than the risk).
- **Filters:** None shown.
- **Testable:** True — res = rolling_max(high, N).shift(1) (prior range high); short if high > res and close < res; entry = close; stop = high + buffer; target = rolling_min(low, N) or entry - k*(stop-entry). Levels on screen are hand-drawn, so N and k are assumptions.
- **Claimed:** Example chart shown hitting target; no win rate stated.
- **Source:** [Forex Trading Secrets](https://www.youtube.com/watch?v=CQcarKy6Xfk) [00:09-00:38]

## Inter-Market Correlation (1)
### Silver/gold relative strength as risk-appetite gauge
- **Style / TF:** positional · 
- **Indicators / concepts:** silver/gold ratio or relative % change, inter-market correlation, risk appetite, lead-lag
- **Setup:** Gold usually moves first; silver follows with bigger percentage moves.
- **Entry:** No entry rule stated; when silver starts outperforming gold it is read as rising risk appetite and stronger industrial-metal demand.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None stated.
- **Testable:** False — Only a regime indicator: ratio = SIL close / GC close; rising ratio = risk-on flag. No trade rules given, so not a standalone strategy.
- **Claimed:** None
- **Source:** [#tradingcorrelation](https://www.youtube.com/watch?v=cXHeOvRTlXE) [00:28-00:34]

## Buy Low Sell High (1)
### HTF high/low sweep + iFVG/support breakout (BL/SH syllabus)
- **Style / TF:** intraday · 4h, 5m
- **Indicators / concepts:** Order block levels indicator (OB Level Logic), 200 close line (likely MA 200), buy low sell high, order block, order block flip, higher-timeframe high/low, liquidity sweep (trap), inverse fair value gap (iFVG), support breakout, risk-reward, trailing stop loss
- **Setup:** Mark the 4-hour (HTF) high and low and order blocks; prefer buying low / selling high relative to these zones.
- **Entry:** Wait for a 5-minute sweep (trap) of the HTF high/low; then enter on a breakout of support or of an iFVG (captions: 'Main 5 minute mein sweep', 'support ya to iFVG ka breakout').
- **Stop loss:** Stop-loss used (SL written); exact placement not visible.
- **Target:** Risk-reward based target; TSL (trailing stop) written; ratio not visible.
- **Filters:** Max 2 SL per day; no overtrading.
- **Testable:** True — On 5m bars: htf_hi/htf_lo = previous 4h bar high/low. Long: low < htf_lo and close > htf_lo (sweep), then wait for close above the high of the most recent bearish FVG (iFVG) or above the last swing high; SL below sweep low; target fixed RR (e.g. 1:2, not stated). Mirror for shorts at htf_hi. Stop trading after 2 losses per day.
- **Claimed:** None
- **Source:** [This Is The Only Trading Syllabus Beginners Need](https://www.youtube.com/watch?v=CYqrF3eXIIg) [00:22]-[00:44]

## Smart Money Concepts (Smc) (1)
### SMC + GEX level confluence (mentioned only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** GEX levels, smart money concepts (SMC), confluence
- **Setup:** Captions indicate the trader looks at SMC concepts and GEX levels, and trades when everything aligns from all sides.
- **Entry:** Not stated on screen.
- **Stop loss:** Not stated on screen.
- **Target:** Not stated on screen.
- **Filters:** Confluence of multiple factors (exact factors beyond SMC and GEX not readable).
- **Testable:** False — Not testable: no rules shown, and GEX levels require options gamma/open-interest data, not OHLCV.
- **Claimed:** None
- **Source:** [On what basis do I take a trade?  #trading](https://www.youtube.com/watch?v=dKDQmpvOgQo) [00:05]-[00:19]

## Scaling Into Shorts (1)
### Gold (XAU/USD) scaled short managed with a risk calculator
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** scaling into shorts, fixed risk per trade via risk calculator, stop-loss exits
- **Setup:** A 'Sell in Gold' plan is broadcast; price shown spiking up into a marked zone before shorting.
- **Entry:** Multiple XAU/USD sell entries layered around 4,075-4,471 price area (several open sell tickets at different prices shown).
- **Stop loss:** Set via the platform's Risk calculator (Stop Loss field); several closed trades show 'Stop Loss' as the close reason.
- **Target:** Take Profit field in risk calculator; specific numeric TP not clearly stated on screen.
- **Filters:** Prop-firm live account; multi-asset desk (forex, commodities, US indices/stocks).
- **Testable:** False — Entry trigger (the Gold short) and exact SL/TP distances are not specified numerically; discretionary multi-entry management, not reproducible from OHLCV.
- **Claimed:** Closed-trade panel shows mixed outcomes (e.g., +554.92, -45.47, -75.92, -6.33) and a total P&L around +58,366 USD; another panel ~+11,898 USD across Nov 21-Dec 2 trades.
- **Source:** [Live Trading at the Trading Floor!](https://www.youtube.com/watch?v=dwckTrpJ7IE&t=35s) [00:35]

## Resistance Level (1)
### Short the retest of a prior multi-touch high zone
- **Style / TF:** intraday · 5m (Change interval dialog appears to show 5 minutes; unconfirmed)
- **Indicators / concepts:** resistance level, prior swing highs, triple top, supply zone, pullback from level, candle close at level
- **Setup:** Earlier in the session price formed several highs at the same area (circled three times plus a double top above), marked with a blue horizontal line and a purple zone, and then dropped. Later price rallies strongly back up into this marked level.
- **Entry:** Short when price reaches the marked level and a candle closes at/just under the line (candle circled with caption 'closing deta h' then 'trade'). Exact trigger not stated on screen.
- **Stop loss:** Above the level (red risk area of the short-position tool above entry); exact distance not readable.
- **Target:** Pullback below the level (green area of the short-position tool); exact price not readable. Trade shown closed around +12,000 to +15,900 USD.
- **Filters:** None shown. Drawing at [00:26]-[00:30] also sketches a possible later move back up through the level with caption 'yahan pe buying kar sakte hain' (can buy here); not clarified without audio.
- **Testable:** True — zone = cluster of >=2-3 prior swing highs within tolerance t over lookback N; after price moves away from zone by X, wait for rally back to zone; short when bar high >= zone_low and close <= zone_high; stop = zone_high + buffer; target = fixed RR or prior swing low (t, N, X, buffer, RR undefined in video)
- **Claimed:** On-screen P/L for this single trade: about +12,143 to +15,942 USD; banner '$12,000+ BOOKED LIVE ON YOUTUBE'; caption '$12000 book kia'.
- **Source:** [Great move captured live 📊](https://www.youtube.com/watch?v=E5U56c6fHYU) [00:21]-[00:50]

## Demand Zone / Shaded Base Rectangle (1)
### Zone base breakout long with TP1/TP2/TP3 ladder (as shown)
- **Style / TF:** intraday · unknown (intraday, roughly 1-5m candles)
- **Indicators / concepts:** TP1/TP2/TP3 horizontal levels (browser tab title mentions 'booming bulls fibonacci str...', so possibly Fibonacci-based), demand zone / shaded base rectangle, consolidation after sharp drop, breakout, multiple take-profit levels
- **Setup:** Sharp decline into a shaded blue rectangle zone; price then consolidates in a tight range just above/inside the zone.
- **Entry:** Long near the bottom of the consolidation (entry line drawn at consolidation low, just above the zone) before the upside breakout; exact trigger not shown.
- **Stop loss:** Inside/below the zone; stop distance shown as 0.164% from entry.
- **Target:** Target at +0.601% (aligned near TP2); position tool shows risk/reward 4.17. TP3 drawn higher.
- **Filters:** None shown. Trade time about 16:30-17:05 on Tue 31 Mar 2026 (chart timezone unknown).
- **Testable:** False — Not codable as shown: zone and TP levels are hand-drawn, entry trigger and timeframe not stated. Approximation idea only: after N-bar drop, detect tight range, buy at range low with stop ~0.16% below and target ~0.6% (RR ~4).
- **Claimed:** Closed P&L label on chart shows 27.320 with Qty 15281 and target amount 517481.66 (units unclear); chat viewers claim many profits.
- **Source:** [Bounce Back Tuesday!  #trading #gold](https://www.youtube.com/watch?v=EB9du_i4uc4) [00:12]-[00:22]

## Trend Side Liquidity (1)
### Trend-side internal liquidity sweep buy after 50-60% pullback
- **Style / TF:** intraday · 
- **Indicators / concepts:** Fibonacci (mentioned in caption, not drawn), trend side liquidity, internal liquidity, liquidity sweep, 50-60% retracement zone
- **Setup:** A strong impulse move up ('Ek bada move'). Measure the move ('scale') and mark the 50-60% retracement zone of it (pink box). Price pulls back and forms a cluster of small equal lows (new internal liquidity) near/above that zone.
- **Entry:** Buy after price sweeps below the internal equal-low line and turns back up (drawn at 00:35-00:41, captions 'aap buy karoge', 'Yahan buying karenge').
- **Stop loss:** Not shown on screen.
- **Target:** Not shown; drawn move after the sweep goes above the prior impulse high.
- **Filters:** Setup shown as invalid ('yeh setup validate nahi hua', 'trade nahi karna') when price breaks down below the 50-60% zone (crossed-out path at 00:45-00:50). Direction: buy in the direction of the prior trend.
- **Testable:** True — swing_up = impulse from swing low L to swing high H; zone = [H - 0.6*(H-L), H - 0.5*(H-L)]; during pullback find >=3 swing lows within small tolerance (equal lows) at or above zone top -> internal_low; entry long when low < internal_low and close > internal_low (sweep and reclaim); cancel if close < zone bottom. Stop/target must be chosen by tester (not given).
- **Claimed:** None
- **Source:** [Day 40: Trend Side Liquidity Explained Simply 📊](https://www.youtube.com/watch?v=EdjMiGow3XI) [00:11]-[01:00]

## Falling Trendline Breakout (1)
### Trendline break then range breakout (BTC)
- **Style / TF:** intraday · unknown (intraday, interval changed during video)
- **Indicators / concepts:** trendline, horizontal support zone, horizontal resistance line, falling trendline breakout, demand zone hold, consolidation breakout
- **Setup:** Price in a down-sloping channel/trendline from a swing high holds a horizontal (green) support zone, then breaks the falling trendline upward.
- **Entry:** Not explicitly shown; chart highlights the upside break of a horizontal resistance line over the post-breakout consolidation range (arrow drawn above the range).
- **Stop loss:** Not shown.
- **Target:** Not shown; arrow drawn pointing higher after range breakout.
- **Filters:** None shown.
- **Testable:** False — Visual-only setup; could approximate as: close > descending trendline AND later close > max(high, N-bar consolidation). Exact parameters not given, so not testable as stated.
- **Claimed:** Exchange screen shows unrealized PnL ~413.03 USDT, ROE ~5.56% on an open BTC position.
- **Source:** [BTC Breakout || Crypto Analysis || 8th November || Monday.](https://www.youtube.com/watch?v=eJl_JPgPUV0) [00:00]-[00:43]

## Small Range Consolidation (1)
### 1H small-range consolidation + FVG test entry, small stop big target
- **Style / TF:** intraday · 1h, 15m
- **Indicators / concepts:** small range consolidation, fair value gap, FVG retest, high risk-reward
- **Setup:** After a sharp decline and a bounce, price forms a small range consolidation (purple box) on the 1H timeframe (label 'Small Range Consolidation on 1Hr Timeframe').
- **Entry:** Long when price comes back to test a fair value gap at the consolidation and the entry activates (label 'FVG Tested Entry Activated'). Exact FVG definition and lower-timeframe used are not shown.
- **Stop loss:** Tight stop just below the FVG/consolidation: 105.11 points (0.167%) on the BTC example.
- **Target:** Large fixed target: 833.48 points (1.327%), risk/reward 7.93 ('Small Stoploss Big TARGET').
- **Filters:** Shown on CPI release day; no explicit news or time filter stated on screen.
- **Testable:** True — On 1H: range = rolling(high,n).max()-rolling(low,n).min(); consolidation if range < k*ATR after a downtrend. Bullish FVG: low[i] > high[i-2]. Enter long when price retraces into the FVG zone; stop = FVG low - small buffer (~0.17%); target = entry + ~8R. n, k and lower-TF logic not given.
- **Claimed:** One BTCUSD buy 10.56 lots: +7,096.22 (62,722.95 to 63,394.94, 2026-07-14 11:15 to 12:39); RR 7.93 'All targets smashed'.
- **Source:** [CPI Data in #trading gold](https://www.youtube.com/watch?v=elf9nd8qpXI) [00:50]-[01:05]

## Risk-Reward Position Tool (1)
### Unspecified 'new forex strategy' (position-tool boxes on chart)
- **Style / TF:** intraday · 
- **Indicators / concepts:** risk-reward position tool
- **Setup:** Not legible from frames; chart shows trade boxes drawn after sharp up/down moves.
- **Entry:** Not shown/legible.
- **Stop loss:** Red/pink zone of position tool visible, but exact rule not shown.
- **Target:** Teal/blue zone of position tool visible; target boxes appear larger than stop boxes, exact RR not legible.
- **Filters:** None visible.
- **Testable:** False — Not testable: no rule, instrument, timeframe or level is readable from frames; audio needed.
- **Claimed:** None
- **Source:** [Booming Bulls New Forex Strategy! || Anish Singh Thakur || Booming Bulls #shorts](https://www.youtube.com/watch?v=ErYF1NutmLc) [00:00]-[00:24]

## Failed Breakout (1)
### Avoid first breakout; trade breakout after repeated (about 5) resistance touches
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** failed breakout, trap, resistance touches, multiple-test breakout
- **Setup:** Horizontal resistance level tested repeatedly; chart shows circled tops at the same level (about 5 touches).
- **Entry:** Take the breakout when price breaks the level after the ~5th touch; a sudden spike above resistance on early touches is marked as a trap.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Caption fragments suggest backtesting the idea first.
- **Testable:** True — res = cluster of swing highs within tolerance; count touches; signal = close > res AND touches >= 5 (number from caption 'panchva'); skip breakouts with fewer touches. SL/TP undefined - must be parameterised.
- **Claimed:** Caption 'SUCCESSFUL BREAKOUT ... definitely profit' (no numbers).
- **Source:** [How to Identify a Failed Breakout? #trading #boomingbulls](https://www.youtube.com/watch?v=EV8weAD-pyU) [00:05]-[00:36]

## Tweezer Bottom (1)
### Tweezer Bottom after downtrend
- **Style / TF:** swing · 
- **Indicators / concepts:** tweezer bottom, equal lows, bullish reversal
- **Setup:** Downtrend in progress (text: formed at the end of the downtrend).
- **Entry:** Not shown. Pattern per diagram: large red candle followed by green candle whose low matches the red candle's low.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Must occur at the end of a downtrend (how to define the downtrend not shown).
- **Testable:** True — downtrend = e.g. close[1] < close[1+N] (N chosen by tester); red = close[1]<open[1]; green = close[0]>open[0]; equal_lows = abs(low[0]-low[1]) <= tol*close[0]. Signal = downtrend and red and green and equal_lows (bullish). Tolerance and trend definition are tester assumptions.
- **Claimed:** None
- **Source:** [Tweezer Bottom Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=FjDo6uYRBtE) [00:02-00:13]

## Horizontal Zone (1)
### Sell spike above a marked horizontal zone with ~1:3 RR (Trade 3)
- **Style / TF:** scalping · 
- **Indicators / concepts:** horizontal zone, spike/overextension, risk-reward 1:3, position tool
- **Setup:** Price consolidates around two white horizontal lines (drawn zone), then rallies sharply above the upper blue line.
- **Entry:** Sell (short) near the top of the spike above the zone (captions 'mark', 'to sell maar', 'sell').
- **Stop loss:** Above the spike high; tool shows Stop 8.7 points (0.222%).
- **Target:** Below the zone; position tool risk/reward ratio ~3.07-3.12.
- **Filters:** None visible.
- **Testable:** False — Zone levels are hand-drawn and timeframe/symbol not readable; approximate idea: if close > upper zone + k*ATR after rally, short with stop above high and target 3R. Thresholds not shown.
- **Claimed:** $40,000+ booked live on YouTube (30 Oct 2026).
- **Source:** [Booked $40,000 Again Live on YouTube ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=fKYZqccqYv4) [00:28]-[00:43]

## High Break (1)
### Trade on break of prior high (Trade 1, Nasdaq)
- **Style / TF:** scalping · 
- **Indicators / concepts:** high break, range box
- **Setup:** Rectangle drawn from the prior swing high; price rallies back to it.
- **Entry:** Caption 'high break pe' (on the break of the high); direction not certain from frames.
- **Stop loss:** Not shown.
- **Target:** Not shown; caption 'nikal' (get out) after spike.
- **Filters:** None visible.
- **Testable:** False — Direction and exit rule unclear without audio.
- **Claimed:** None
- **Source:** [Booked $40,000 Again Live on YouTube ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=fKYZqccqYv4) [00:05]-[00:11]

## Breakout Into Resistance (1)
### Sell rejection at order-flow / call-resistance level after news breakout (discretionary)
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** order flow heatmap ('Order flow Setup'), Call Resistance level, breakout into resistance, liquidity / order-flow wall, news-driven spike, rejection short
- **Setup:** Gold breaks out above a prior range high (white line drawn) during news and runs into a red heatmap band labelled as order-flow resistance and a 'Call Resistance' line.
- **Entry:** Short after price touches the resistance band and turns down (captions 'aa raha hai', 'touch kiya', 'sell ban sakta'); exact trigger candle not stated.
- **Stop loss:** Red risk zone above entry, around/above the spike high; exact value not readable.
- **Target:** Green zone below; position held as price fell; total ~+101k USD booked across positions ('Close all XAU/USD positions').
- **Filters:** News event on gold ('Gold pe news', 'Positive news'); trader mentions holding about 1 hour 45 minutes under stress.
- **Testable:** False — Partially: breakout above N-bar high followed by bearish close back below within the spike could be coded, but the key filter (order-flow heatmap / options 'Call Resistance' level) is not derivable from OHLCV.
- **Claimed:** Shown P/L +25,660 on one view and about +101,170 to +101,458 when closing all XAU/USD positions; promo thumbnail claims '$125,000 LIVE'.
- **Source:** [Check the related video below for the full live trading video 👇#trading #forex](https://www.youtube.com/watch?v=FP1RyvESeag) [00:08]-[00:54]

## Inverse Fair Value Gap (Ifvg) (1)
### NY session 5-min IFVG bearish continuation (from promo Telegram post)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** inverse fair value gap (IFVG), fair value gap (FVG), bearish momentum, NY session
- **Setup:** NY session; 5-min IFVG confirmation; price retraces into a bearish FVG, triggering the start of bearish momentum.
- **Entry:** Enter short on new lows of the previous candle (break of prior candle low).
- **Stop loss:** Not shown.
- **Target:** Not shown; post says target hit in a single candle. Mentions a 'Negative RRR Strategy' (text cut off).
- **Filters:** NY session only.
- **Testable:** True — On 5m bars during NY session: detect bearish FVG (high[i] < low[i-2]); when price retraces into the gap and the bullish FVG below has been inverted (IFVG), short when low < low[1]; stop/target must be assumed (not shown).
- **Claimed:** 'Target Smashed in a single candle!!'; separate post '100++ Pips captured with all of you'.
- **Source:** [Why is Trump interested in Greenland?](https://www.youtube.com/watch?v=G1-YKmaJT54) [01:14.5]

## Three Inside Down (1)
### Three Inside Down (bearish harami + confirmation)
- **Style / TF:** swing · 
- **Indicators / concepts:** three inside down, bearish harami, confirmation candle
- **Setup:** Candle 1: large up (green) candle. Candle 2: smaller down (red) candle contained within candle 1.
- **Entry:** Not shown. Pattern is complete when candle 3, a down candle, closes below the close of candle 2.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown (no prior-trend requirement stated on screen).
- **Testable:** True — c1 = close[2]>open[2] and (close[2]-open[2]) large; c2 = close[1]<open[1] and max(open[1],close[1])<=close[2] and min(open[1],close[1])>=open[2]; c3 = close[0]<open[0] and close[0]<close[1]. Signal = c1 and c2 and c3 (bearish). 'Large' threshold must be chosen by tester.
- **Claimed:** None
- **Source:** [Three Inside Down Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=gigOeitgwAk) [00:02-00:13]

## Three Inside Up (1)
### Three Inside Up bullish reversal
- **Style / TF:** swing · 
- **Indicators / concepts:** Three Inside Up, candlestick pattern, harami, downtrend, bullish reversal
- **Setup:** Pattern must form after a downtrend (caption).
- **Entry:** Not shown. Pattern as drawn: candle 1 tall red; candle 2 small green with body inside candle 1 body; candle 3 tall green, opening inside candle 2 body and closing above candle 1 open.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Downtrend context only; how the downtrend is measured is not shown.
- **Testable:** True — c1 = close[2] < open[2]; c2 = close[1] > open[1] and open[1] > close[2] and close[1] < open[2]; c3 = close > open and close > open[2]; downtrend = close[3] < sma(close, n)[3] (n undefined); signal = c1 and c2 and c3 and downtrend -> bullish
- **Claimed:** None
- **Source:** [Three Inside Up Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=gx1vSGorHnM) [00:02]-[00:13]

## Bearish Engulfing (1)
### Bearish Engulfing
- **Style / TF:** swing · 
- **Indicators / concepts:** bearish engulfing, sellers overtaking buyers
- **Setup:** Candle 1: up (green) candle.
- **Entry:** Not shown. Pattern is complete when candle 2, a larger down (red) candle, engulfs candle 1 (diagram shows red body top above and bottom below the green body).
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — close[1]>open[1] and close[0]<open[0] and open[0]>=close[1] and close[0]<=open[1] and (open[0]-close[0])>(close[1]-open[1]) -> bearish signal.
- **Claimed:** None
- **Source:** [Bearish Engulfing Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=H74WxnxakFE) [00:02-00:13]

## Resistance Zone Drawn From Candle Bodies (1)
### Body-marked resistance rejection then support-zone break - short
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** resistance zone drawn from candle bodies, rejection, break of support zone
- **Setup:** Mark a resistance zone at candle bodies (not wicks) on a prior high; price rallies into the zone and rejects.
- **Entry:** Short as price breaks down below the lower blue support zone after the rejection (entry 64,293.3 shown).
- **Stop loss:** Above the recent small consolidation high (red zone of the position tool, small relative to target).
- **Target:** Lower horizontal level (blue line) well below; position closed near 63,720.
- **Filters:** None visible.
- **Testable:** True — zone_top = max(open,close) of prior swing-high candles; after price touches zone and closes lower, track support = recent consolidation low; short when close < support; stop = consolidation high; target = RR ~7 or prior lower level.
- **Claimed:** Closed P&L ~+901 USDC (ROI 44.87%) on 50x; on-screen captions '$2000', '80%'; position tool Risk/Reward Ratio 8.07 and 6.95.
- **Source:** [BTC Short Worked Exactly As Planned](https://www.youtube.com/watch?v=he4wxOBQaSc) [00:26]-[00:33]

## London Session High (1)
### London-high liquidity sweep + 5m IFVG short (Telegram promo screenshot)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** London session high, liquidity sweep, NY session, inverse fair value gap, bearish FVG retrace
- **Setup:** London highs; multiple liquidity sweeps in the NY session.
- **Entry:** 5-minute IFVG confirmation; price retraces into a bearish FVG, triggering bearish momentum; entered on new lows of the previous candle.
- **Stop loss:** Not shown.
- **Target:** Not shown (post says target hit in a single candle).
- **Filters:** NY session after London highs are swept.
- **Testable:** False — Entry is partly codeable (London-session high, NY-session sweep above it, 5m bearish FVG retest, sell-stop below prior candle low), but stop and target rules are not shown, so it cannot be backtested as a full strategy.
- **Claimed:** Telegram post: 'Target Smashed in a single candle!!' (single example, promotional).
- **Source:** [The Hidden Truth About Gold!](https://www.youtube.com/watch?v=heg5qyhI03Q&t=93s) [01:33]

## Stock Shortlist Via Chatgpt By Type And Market Cap (1)
### Weekly Bollinger Band lower-band buy for investing
- **Style / TF:** positional · 1w, 1d
- **Indicators / concepts:** Bollinger Bands (settings not shown), stock shortlist via ChatGPT by type and market cap, lower Bollinger Band buy, support zone
- **Setup:** Shortlist stocks (asked from ChatGPT by stock type and market cap). On the weekly chart, price has fallen to/below the lower Bollinger Band.
- **Entry:** Visually, buy where price touches the lower band and turns up ('yahan uthaya ho'); exact trigger not stated on screen.
- **Stop loss:** Not stated. On the daily chart example the position tool stop sits just below a horizontal support box.
- **Target:** Not stated; example shows ~50% (51.84%) gain over 17 weeks, price riding the upper band.
- **Filters:** Weekly timeframe; stock picked from the shortlist.
- **Testable:** True — Weekly BB(20,2) assumed (settings not shown): if low_w <= lower_band and close_w > open_w (bullish weekly candle) -> buy next week open; exit rule unknown (e.g., close below middle band or fixed % target). Mark settings and exit as assumptions.
- **Claimed:** Example shown: +51.84% in 17 bars (119 days) after buying near the lower band.
- **Source:** [Stock Investing Explained For Beginners](https://www.youtube.com/watch?v=Hf2n74oop2c) [00:30]-[00:43]

## Swing High (1)
### Downtrend Fibonacci 50% retracement short with 5m confirmation
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** Fibonacci retracement (0.382, 0.5, 0.618, 0.786), swing high, swing low, retracement, liquidity sweep, double top, multi-timeframe
- **Setup:** Downtrend on 1h with a clear swing high and swing low. Fib drawn from the swing-high wick to the swing-low wick.
- **Entry:** When price retraces up to about the 50% level, switch to 5m and enter short after a liquidity sweep or a double top forms at that level (speech/captions '50% pe aaya', 'tum 5 minute pe shift hue', 'liquidity sweep mila ya double top mila').
- **Stop loss:** Not stated.
- **Target:** The swing low (Fib 0 level) can be taken as target; speaker adds price can also go below it (speech 'ye target le sakte ho, uske neeche bhi ja sakta hai'). Drawing shows price falling past the swing low.
- **Filters:** Must be a downtrend with a defined swing; Fib anchored on wicks.
- **Testable:** True — On 1h: identify last swing high H and swing low L with H before L (downtrend). fib50 = L + 0.5*(H-L). When 1h high reaches fib50 (and below fib78.6), on 5m require a double top (two highs within x% of each other) or a wick above a recent 5m high that closes back below; short; target L (optionally trail beyond L); stop not specified in video (tester choice, e.g. above 0.786 or the 5m high).
- **Claimed:** None
- **Source:** [Fibonacci Retracement Explained For Beginner Traders 📈](https://www.youtube.com/watch?v=Hn52t3ltqqg&t=53s) [00:53]

## Risk-Reward 1:1 (1)
### Exit counter-trend scalp early; re-enter with the trend (trade management example)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** risk-reward 1:1, against-the-trend trade, trade management, momentum, trade with the trend
- **Setup:** Gold 1m chart with drawn horizontal lines (red, blue, orange). Caption implies a counter-trend sell with RR 1 was taken.
- **Entry:** Not shown precisely; sell position box drawn after a spike-and-reversal near the red line; later a buy after a bounce from lows ('confirm').
- **Stop loss:** Position box red area above entry for the sell; for the trend trade captions say no SL hit so far.
- **Target:** RR 1 stated for the scalp; counter-trend trade cut near small profit (+240/+300) instead of waiting; trend trade exited on momentum ('we have to exit now based on momentum').
- **Filters:** US market open/view mentioned as reason to cut the counter-trend trade ('khulne ke pehle' = before it opens).
- **Testable:** False — Discretionary; entry levels and trend definition not visible. Rule idea only: cut trades taken against the higher trend at breakeven/small profit before a major session open.
- **Claimed:** $18,000+ booked live on YouTube; final P&L widget +18,745.
- **Source:** [Booked Live With Smart Trade Management ✅ #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=HQ48_zdZ0Lk) [00:08]-[00:53]

## High Volume Node (1)
### 3-step pre-entry checklist at HVN/POC level
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** Volume profile (HVN, POC), Volume, high volume node, point of control, candle confirmation, pre-defined risk
- **Setup:** Decide the risk first, then mark levels. In the example, price rallies into a shaded HVN area containing the POC.
- **Entry:** Entry trigger = candle shape + volume at the level, judged on a candle that closes on the 5-minute timeframe (on-screen note '5M>1M').
- **Stop loss:** Not shown on screen; step 1 says only 'Decide Risk'.
- **Target:** Not shown on screen.
- **Filters:** Trade only at pre-marked levels (HVN/POC). Use the 5m candle close, not 1m.
- **Testable:** False — The parts can be built from OHLCV: a session volume profile (POC/HVN from volume-by-price), the rejection-candle shape and relative volume on a closed 5m bar. But trade direction, the exact candle shape, and the stop/target are not stated on screen. Audio is needed before this can be coded.
- **Claimed:** None
- **Source:** [3 Steps I Follow Before Every Trade Entry!](https://www.youtube.com/watch?v=hQUzPpf5qMU) [00:00]-[00:35]

## Breakeven (1)
### Scalp trade management: breakeven at 50%, trail after 80% (mentor example)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** breakeven, trailing stop, trade management
- **Setup:** Any open scalp trade with a defined target (example was a long in US Tech / Nasdaq).
- **Entry:** Not stated (entry setup not described).
- **Stop loss:** Move stop to breakeven once 50% of the target distance is reached.
- **Target:** After 80% of the target distance, exit via trailing stop.
- **Filters:** None stated.
- **Testable:** True — Overlay on any entry: if (price - entry) >= 0.5*(target - entry): sl = entry; if >= 0.8*(target - entry): trail sl (trail method not specified).
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 4 || Booming Bulls](https://www.youtube.com/watch?v=I76rHQoUOag&t=1227s) [20:27]

## News Trading (1)
### News-candle order timing rule (host)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** news trading, event candle
- **Setup:** Scheduled high-impact release (CPI).
- **Entry:** Do not keep orders pre-placed before the news; place the order only when the event candle forms / after seeing it, at most a few seconds (about 5s) before the candle closes, never a minute before.
- **Stop loss:** Not stated.
- **Target:** Not stated; separately, real trading starts roughly 15-30 minutes after the event and one should plan only small moves after a big event move.
- **Filters:** Event time.
- **Testable:** False — Requires news calendar and sub-minute execution; rule is about order timing, not an OHLCV signal.
- **Claimed:** None
- **Source:** [The Traders Battle || Episode 4 || Booming Bulls](https://www.youtube.com/watch?v=I76rHQoUOag&t=1044s) [17:24]

## Previous Day Low (Pdl) (1)
### NIFTY Fibonacci 0.5-0.618 / previous-day-low zone option buy
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** Fibonacci retracement, previous day low (PDL), Fibonacci golden zone, weekly expiry option buying
- **Setup:** On 1h NIFTY, Fibonacci drawn from the 29 Jul swing low (24,188.8) to the August high (24,772.6); price pulls back to the 0.5 (24,480.7) / 0.618 (24,411.8) area, highlighted as a grey zone on the 5m chart (~24,410-24,435). A separate 5m chart marks the PDL grey zone (~24,520).
- **Entry:** Telegram 11 Aug 09:20: 'BUY NIFTY 24650 PE' (sell view toward PDL). Telegram 12 Aug 09:30: 'BUY NIFTY 24450 CE' from the Fibonacci zone.
- **Stop loss:** Not shown. Telegram 11 Aug: exit remaining quantity if market goes above 24,512.20.
- **Target:** Not shown numerically; Telegram 11 Aug says 'heading towards Target 2' then 'Final Target Hit'.
- **Filters:** Weekly-expiry options.
- **Testable:** False — Partly codable: fib levels from swing low/high; long when 5m low touches 0.5-0.618 band and closes back above. Option strike selection and exit levels not shown.
- **Claimed:** 11 Aug 24650 PE: position screen shows realised return about +2,04,246. 12 Aug 24450 CE: 'Cut your positions' (loss shown on position screen).
- **Source:** [This Week’s Market Setups Explained || Trade Logic Series](https://www.youtube.com/watch?v=ICLtOgd6zAA) [05:06]-[06:06]

## Candlestick Pattern Filter (1)
### Delta-filtered morning star / evening star
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** volume delta, candlestick pattern filter
- **Setup:** Morning star at bottom should have negative delta (sellers trapped); evening star at top should have bullish delta (buyers trapped).
- **Entry:** Trade the pattern only when the delta divergence is present.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None
- **Testable:** False — Needs delta data in addition to OHLC pattern detection.
- **Claimed:** Said to work better than unfiltered stars.
- **Source:** [How to Use Order Flow in Trading? || Masterclass](https://www.youtube.com/watch?v=ieZ--wMeSxE&t=1222s) [20:22]

## London High (1)
### NY-session liquidity sweep + 5m IFVG short (Telegram post shown in promo)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** London high, liquidity sweep, NY session, inverse fair value gap (IFVG), bearish fair value gap, previous candle low break
- **Setup:** Price trading above London session highs; multiple liquidity sweeps during the NY session; 5m IFVG confirmation.
- **Entry:** Price retraces into a bearish FVG which triggers bearish momentum; entry on a new low of the previous candle.
- **Stop loss:** Not shown.
- **Target:** Not stated; post says 'Target smashed in a single candle'.
- **Filters:** London highs and NY session timing.
- **Testable:** False — Components are OHLCV-codable (London high = max high of London session; sweep = high above it then close back below; IFVG/FVG = 3-candle gap logic on 5m; entry = break below previous candle low) but stop and target are not given, so a full backtest needs assumptions.
- **Claimed:** Telegram post claims target hit in a single candle.
- **Source:** [AI models and Strategies beat S&P 500! #trading](https://www.youtube.com/watch?v=IlBzur9R624&t=71s) [01:11]

## Session Behaviour (1)
### Pre-US-open 2-hour window behaviour (crypto)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** session behaviour, time-of-day bias, US market open momentum, consolidation
- **Setup:** Mark the 2-hour box 4:30-6:30 PM IST (before the 7:00 PM IST US open, per speaker) on BTC. Classify the box: (a) price rose during the box, (b) price fell then recovered back to the middle of the box, (c) price consolidated.
- **Entry:** Case (a) or (b): sell around the middle/top of the box at the start of the 6:30-7:30 PM IST window (he scaled in: 50% first, rest higher). Case (c): no edge (50-50).
- **Stop loss:** None used in the competition (full-risk, liquidation was the stop); later used a trailing stop to lock profit. Not a recommended rule for normal trading.
- **Target:** Planned exits at important levels below; booked via trailing stop after reversal.
- **Filters:** Analyse BTC, trade ETH because ETH moves ~1.5x BTC (BTC 2% -> ETH 3%). Expect momentum at US cash open.
- **Testable:** True — For each day, compute BTC return and path over 11:00-13:00 UTC (4:30-6:30 PM IST); if box return > 0 or (box low made first and close near mid), test short ETH from 13:00 to 14:00 UTC; compare distribution vs consolidation days (box range < threshold).
- **Claimed:** Speaker's 2-month chart study: after an up-move in the box, market fell 70-80% of the time; after fall-and-recover to middle it also fell; only ~2-3% of cases went straight up; consolidation ~50-50.
- **Source:** [Story Behind 2nd Place in the Coinbase Champions](https://www.youtube.com/watch?v=ILYNUsfqTEs) [04:03]-[05:03]

## Time-Window High/Low Range (1)
### 11:30-12:30 range Fibonacci sell (Advanced Gold Fib strategy)
- **Style / TF:** intraday · 
- **Indicators / concepts:** Fibonacci retracement/extension, time-window high/low range, Fibonacci levels, sell after rally above range
- **Setup:** Mark the high and low of gold between 11:30 and 12:30 (on-screen label) and draw the Fib tool across that range; in the example price later rallied well above the range and stalled.
- **Entry:** Short shown as 'Sell Entry activated' at a horizontal level below the post-range rally high; the exact Fib level used is not readable/stated.
- **Stop loss:** Red risk zone of the position box sits above the entry (exact level not stated).
- **Target:** Teal target zone below the entry, extending down toward the lower drawn levels; marked 'TARGET HIT' in the example. RR not readable.
- **Filters:** Time window 11:30-12:30 (timezone not shown; Indian broker/IST context likely but unconfirmed).
- **Testable:** False — Partially codable once levels are known: rng_hi/rng_lo = max(high)/min(low) of bars 11:30-12:30; fib levels = rng_lo + k*(rng_hi-rng_lo); short at the (unknown) level after price trades above rng_hi. Entry level, stop and target Fib ratios are not given visually.
- **Claimed:** Shown XAUUSD trade history with sell trades closed around 3969.74 and profit figures (e.g. 33,385.00, P/L +8,547.00); presented as results, not as a strategy statistic.
- **Source:** [Gold #trading strategy Advanced](https://www.youtube.com/watch?v=IPM0sg4m534) [00:31]-[00:47]

## Descending Triangle (1)
### Descending triangle / wedge breakdown short
- **Style / TF:** scalping · 3m, 5m
- **Indicators / concepts:** descending triangle, wedge breakdown, support break, defined risk-reward
- **Setup:** BTCUSDT consolidating into a contracting triangle/wedge with a down-sloping upper trendline; price pressing against the lower support of the range.
- **Entry:** Short on the breakdown below the triangle/range support (position tool drawn from entry near 70,965 downward).
- **Stop loss:** Just above the triangle / recent swing high (stop marked ~0.13% above entry in one drawing).
- **Target:** Lower support extension; drawings show Risk/Reward Ratio 4.42 and 1.84 to the downside.
- **Filters:** None stated visually.
- **Testable:** True — Detect contracting range (lower highs via down trendline, flat/declining support); enter short on close below support; stop above swing high; target at fixed RR multiple. Approximate from OHLCV but trendline/triangle detection is heuristic.
- **Claimed:** '$54,000 BOOKED IN BITCOIN'; Exness withdrawal 72,958.41 USDT; MT5 history Profit 54,209.70
- **Source:** [Bitcoin doesn't take weekends off.](https://www.youtube.com/watch?v=iSL7GCTs30c) [00:05]-[00:52]

## Bearish Harami (1)
### Bearish Harami
- **Style / TF:** swing · 
- **Indicators / concepts:** Bearish Harami, inside body, candlestick pattern
- **Setup:** Not shown (no trend context in frames).
- **Entry:** Not shown. Pattern: bar1 long green; bar2 small red whose open and close both lie inside bar1's body.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — c1 = close[1] > open[1] and body[1] > k*avg_body; c2 = close < open and open <= close[1] and close >= open[1] and body < body[1]; signal = c1 and c2 -> bearish (k undefined)
- **Claimed:** None
- **Source:** [Bearish Harami Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=j5ng9AGXpd4) [00:02]-[00:13]

## Horizontal Resistance (1)
### Failed breakout above horizontal resistance - short (gold)
- **Style / TF:** intraday · unclear (intraday, appears 1m-5m)
- **Indicators / concepts:** horizontal resistance, false breakout / sweep above highs, rejection
- **Setup:** Horizontal line drawn across two prior swing highs in an uptrend (blue line on chart).
- **Entry:** Short after price spikes above the line with long upper wicks and then closes back below it (entry box placed just under the line after the rejection).
- **Stop loss:** Above the spike high / above the drawn line (red zone of position tool).
- **Target:** Green target line drawn well below entry near the prior swing low area; phone feed shows XAUUSD sell 4383.795 -> 4365.326 and 'Gold Final Target Smashed'.
- **Filters:** None visible.
- **Testable:** True — res = max(high of two prior swing highs within N bars); if high > res and close < res: short at close; stop = high of spike bar + buffer; target = recent swing low or fixed RR. Exact parameters not shown.
- **Claimed:** Phone feed: 'Gold Final Target Smashed'.
- **Source:** [Comment below - How was your trading day today?](https://www.youtube.com/watch?v=JS4ZHNEOPtk) [00:43]-[01:02]

## Support/Resistance Line (1)
### Reclaim of horizontal level - long (crude oil)
- **Style / TF:** intraday · unclear (intraday)
- **Indicators / concepts:** support/resistance line, breakout and retest
- **Setup:** After a sell-off, price makes a low and returns to a drawn blue line (slightly rising) that earlier acted as support/resistance.
- **Entry:** Long once price moves back above the drawn line (position tool placed at the line).
- **Stop loss:** Just below the line / below the recent low (red bars drawn under entry).
- **Target:** Green target line near the prior swing high above.
- **Filters:** None visible.
- **Testable:** False — Line placement is discretionary and only shown visually; could be approximated as close crossing above a prior swing level after a lower low, but exact rule not shown.
- **Claimed:** Telegram: 'USOIL First Target Hit, beginners can book profits here and make this trade risk free'; later 'ALL TARGETS SMASHED, Book profits everyone'.
- **Source:** [Comment below - How was your trading day today?](https://www.youtube.com/watch?v=JS4ZHNEOPtk) [00:19]-[00:41]

## Triangle Pattern (1)
### BTC triangle breakdown short (weekend)
- **Style / TF:** intraday · 
- **Indicators / concepts:** triangle pattern, breakdown, short
- **Setup:** Bitcoin consolidating in a converging triangle (blue lines) on the intraday chart.
- **Entry:** Short on the breakdown below the triangle (entry area ~70,7xx per phone positions).
- **Stop loss:** Red stop box just above the entry/triangle (exact level not readable).
- **Target:** Green target box well below entry; price dropped through it (~70,45x exits).
- **Filters:** Traded on a Sunday (crypto weekend session).
- **Testable:** False — Only shown visually; could approximate as: detect contracting range (falling highs, rising lows over N bars), short on close below lower trendline, SL above last swing high, TP at fixed R. Rules not stated.
- **Claimed:** '$17,000 + Sunday'; phone shows profit ~17,272.29 with balance ~22,272.29.
- **Source:** [Weekend Live #trading Bitcoin](https://www.youtube.com/watch?v=jsW68ukvuSI) [00:04]-[00:20]

## Major Support (1)
### Reliance swing: triple bottom at major support with daily confirmation
- **Style / TF:** swing · 1d
- **Indicators / concepts:** major support, triple bottom
- **Setup:** Price coming to form a third bottom at major support (history: previous visit gapped down then rallied 4 days).
- **Entry:** Wait for an additional daily candle; enter near the close of the confirming daily candle.
- **Stop loss:** Not stated.
- **Target:** Not stated; ~2% move, ~Rs 1.42 lakh open profit.
- **Filters:** None
- **Testable:** True — detect third touch of horizontal support within tolerance on daily; enter at close of next bullish daily candle.
- **Claimed:** Over 2% move, Rs 1.42 lakh open profit.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=kbrLS_6TmQA&t=610s) [10:10]

## Session Range (1)
### Gold time-window Fibonacci extension
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** Fibonacci retracement/extension (custom levels -1, -0.62, 0, 0.5, 1, 1.27, 1.62, 2), session boxes (Sydney/Tokyo/London), session range, Fibonacci extension targets
- **Setup:** Mark the high and low of a fixed time window (viewer comments and author reply point to roughly 11:30-12:30 IST, highlighted on the time axis) on XAUUSD; draw the Fibonacci from that range with 0/1 at the range ends.
- **Entry:** Not visible; likely after price leaves the window range, direction rule not shown.
- **Stop loss:** Not visible.
- **Target:** Extension levels -0.62 / -1 (upside example) or 1.27 / 1.62 / 2 (downside example) are where price is shown reaching.
- **Filters:** Specific intraday time window only; pre-London vs 11:30-12:30 IST timing debated in comments.
- **Testable:** True — hi,lo = max/min of bars 11:30-12:30 IST; rng=hi-lo; up targets hi+0.62*rng, hi+1*rng; down targets lo-0.27*rng, lo-0.62*rng, lo-1*rng; measure how often price reaches each extension after window (entry/stop rule unknown).
- **Claimed:** None
- **Source:** [Gold #trading Strategy !!](https://www.youtube.com/watch?v=kCMZhMTXgwo) [00:09]-[01:55]

## Bearish Structure (1)
### Head-and-shoulders retest swing short (crude oil)
- **Style / TF:** swing · 1d, 1h
- **Indicators / concepts:** bearish structure, head and shoulders, retest, breakeven management, scaling in
- **Setup:** Bearish structure with a head-and-shoulders-like pattern; price comes back to retest.
- **Entry:** Sell when the lower timeframe shows a retest-and-fail sell situation.
- **Stop loss:** Managed to breakeven (details not stated).
- **Target:** Move of about 5-7%.
- **Filters:** Normally adds quantity on pullbacks; here price fell straight so no add.
- **Testable:** False — Pattern and retest were visual; insufficient rule detail.
- **Claimed:** ~$3,000 with 2 lots.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc&t=245s) [04:05]

## Sniper Entry (1)
### Sniper entry / FVG-zone reclaim buy
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** sniper entry, liquidity sweep, fair value gap, zone
- **Setup:** At an important level after a sweep (gold) or price entering an FVG and coming back above a zone in a bullish market (BTC).
- **Entry:** Enter after a super-bullish candle / good closing after the sweep.
- **Stop loss:** Small, below the candle/zone.
- **Target:** Not specified; claimed ~$8,000 each on gold and BTC examples; one gold variant (23 Sept) stopped out.
- **Filters:** Intraday traders should not adopt swing traders' bearish view blindly.
- **Testable:** True — Sweep of swing low (wick below, close above) followed by bullish candle with close > prior high -> long; SL below sweep low.
- **Claimed:** ~$8,000 on gold and ~$8,000 on BTC examples (self-reported).
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=kE4g95uzqTc) [05:06]-[06:06], [10:09]-[11:09]

## Liquidity Sweep Into Demand (1)
### Target 1 then breakeven exit (USOIL)
- **Style / TF:** intraday · 3m, 15m
- **Indicators / concepts:** horizontal zone, liquidity sweep into demand, breakeven stop after T1
- **Setup:** USOIL 3m (27 Jul): sharp drop into a large demand zone (~81.9-82.15) then bounce; 15m (29 Jul): sharp rally candle.
- **Entry:** Long after the reaction from the zone (3m entry ~82.4 inside a small box).
- **Stop loss:** Below the demand zone (3m) / below entry candle (15m).
- **Target:** 15m chart labels 'Target 1 Hit' then 'Breakeven Exit After Target 1' - remaining position exited at entry.
- **Filters:** None readable.
- **Testable:** False — Exit management (partial at T1, rest to breakeven) is codeable; entry zone is discretionary.
- **Claimed:** None
- **Source:** [Trading Setups That Worked This Week || Trade Logic Series](https://www.youtube.com/watch?v=KnGweRCmB3Y) [02:32]-[02:42], [05:59]-[06:19]

## Quarterly Results (1)
### Earnings reaction check: beat or miss the analyst poll
- **Style / TF:** swing · 1d
- **Indicators / concepts:** quarterly results, analyst consensus (poll), beat vs miss, EBITDA margin, expectations priced in
- **Setup:** Company announces quarterly results (Q1-Q4).
- **Entry:** No entry rule given; framework to interpret the result: compare Revenue, Net Profit, EBITDA and EBITDA Margin against the poll (average of all analyst estimates).
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Do not judge results on profit alone; a beat or miss vs the poll drives the share-price reaction.
- **Testable:** False — Not testable from OHLCV alone; needs quarterly fundamentals and consensus estimates (surprise = actual - consensus). Could flag post-result gap direction vs surprise sign if such data were added.
- **Claimed:** None
- **Source:** [Why Stocks Fall Even After Good Results? | Quarterly Results Explained | Beat vs Miss the Poll](https://www.youtube.com/watch?v=ku7kag7b3Qg) [00:12]-[00:58]

## Divergence (1)
### Bullish divergence (price lower low vs related indicator/market higher low) with confirmation
- **Style / TF:** intraday · unspecified
- **Indicators / concepts:** related indicator or correlated market (e.g. DXY), unspecified, divergence, correlation, liquidity, confirmation candle, market structure
- **Setup:** EUR/USD makes a new low (Low 2 lower than Low 1) while a related indicator or market makes a higher low, i.e. does not confirm the weakness. Check the market context and liquidity first.
- **Entry:** Do not enter immediately on divergence ('turant trade lena galti hogi'); wait for price confirmation, shown as a bullish confirmation candle ('CONFIRMED').
- **Stop loss:** Not stated on screen.
- **Target:** Not stated on screen.
- **Filters:** 01 check the market, 02 liquidity, 03 whether price is getting confirmation. Correlation (e.g. DXY vs EURUSD) can break down, so check rolling correlation.
- **Testable:** True — Approximation: find swing lows L1, L2 in EURUSD with low[L2] < low[L1]; compute indicator (e.g. RSI 14, or inverted DXY close) at same pivots with ind[L2] > ind[L1] -> bullish divergence flag. Enter long only after a confirmation bar (close > high of the divergence-low bar, or bullish engulfing). Optional filter: rolling corr(DXY, EURUSD) < -0.5. SL/TP not given; must be assumed (e.g. SL below L2). Indicator and confirmation definition are assumptions.
- **Claimed:** None
- **Source:** [Forex Correlation & Divergence Explained | How Smart Money Traders Read the Market](https://www.youtube.com/watch?v=KzTQZ0LZ3hY) [00:26]-[00:47]

## Atr (1)
### ATR remaining-range filter to choose trade type (breakout/retest vs reversal)
- **Style / TF:** intraday · 5m, 1d
- **Indicators / concepts:** ATR (chart shows 'ATR 24 RMA' on the 5m chart; daily ATR implied by the captions), ATR, range already travelled today, remaining ATR, breakout and retest, reversal trading, type of trade
- **Setup:** Compare how far price has already moved today with the ATR. Caption example: ATR $2000, Bitcoin moved only $700 today, so about $1400 is still left.
- **Entry:** When a large part of the ATR is still unused, choose breakout and breakout-and-retest trades (stated in captions). The chart example shows a move of about 546 points against an ATR of about 500 followed by a reversal, implying reversal trades once the ATR has been used up. Exact entry trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown; the remaining ATR is implied as the room left for the move.
- **Filters:** ATR-based: remaining range = ATR minus today's move.
- **Testable:** True — atr = ATR(period n) on the reference timeframe (n and timeframe not clearly stated; chart shows ATR 24 RMA); moved = session_high - session_low (or abs(close - session_open)); remaining = atr - moved; if remaining >= k * atr: allow breakout / breakout-retest setups; if moved >= atr: allow only reversal setups; k undefined in video.
- **Claimed:** None
- **Source:** [Let’s learn how to use ATR for a perfect entry! #trading](https://www.youtube.com/watch?v=l-fcCGE5AA0) [00:10]-[01:13]

## Tweezer Top (1)
### Tweezer Top (and Tweezer Bottom) pattern
- **Style / TF:** swing · 
- **Indicators / concepts:** Tweezer Top, Tweezer Bottom, equal highs, equal lows, momentum shift
- **Setup:** Not shown. No prior-trend condition appears on screen.
- **Entry:** Not shown. Tweezer Top: two consecutive candles with very similar highs (drawn as green then red, red body much longer). Tweezer Bottom: two consecutive candles with very similar lows.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Pattern is 'more important' when there is a strong momentum shift between candle 1 and candle 2 (e.g. green to a large red, as drawn).
- **Testable:** True — tweezer_top = abs(high[0] - high[-1]) <= tol * high[-1] (tol undefined); stronger if close[-1] > open[-1] and close[0] < open[0] and body[0] large vs body[-1]; tweezer_bottom = abs(low[0] - low[-1]) <= tol * low[-1]; direction bearish/bullish implied by name only
- **Claimed:** None
- **Source:** [Tweezer Top Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=L02muS6W6VM) [00:03]-[00:13]

## Indicator Confluence (1)
### 200 EMA trend + RSI break confluence on 5-15 min
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** EMA 200, RSI, indicator confluence, trend filter
- **Setup:** Trend judged by price relative to the 200 EMA on a 5-15 minute chart (caption: moving average ke upar = trend).
- **Entry:** When the RSI value breaks a level (animated RSI line rising through a level); exact RSI level not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Use at least 2-3 indicators together; never one indicator alone.
- **Testable:** True — long if close > EMA200 (5m/15m) and RSI(14?) crosses above level L; L and RSI period unknown - parameterise; mirror for shorts is not shown.
- **Claimed:** None
- **Source:** [What Indicators generated Buy or Sell Entry?  #trading #boomingbulls](https://www.youtube.com/watch?v=lacdrZUn-tY) [00:04]-[00:27]

## Risk-Reward (1)
### BTC 5m short with ~4.3R target (shown, not taught)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** horizontal levels, risk-reward, hold to target
- **Setup:** BTC/USD 5m; price rejected from a level area (several red horizontal lines) after a spike.
- **Entry:** Short near the top of the rejection (visual only).
- **Stop loss:** Small red zone just above entry/recent high.
- **Target:** Large green zone below; Risk/Reward Ratio 4.34 shown; one target label reads 'Target: 1,112.50 (1.613%)'.
- **Filters:** None stated.
- **Testable:** False — Levels hand-drawn and entry reason not stated; not codable from frames.
- **Claimed:** +$36,482 booked live (title says $36,000+); floating P&L peaked ~+40,209.
- **Source:** [$36000+ Booked live on YouTube🚀 #trading #forex #trading](https://www.youtube.com/watch?v=ldIJzUd4KNA) [00:00-01:16]

## Pre-Packaged Signal Strategies (1)
### Lemonn Bolt Trades auto-signal following (e.g. 'Booming Bulls Put SuperTrend')
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** SuperTrend (named in strategy title, settings not shown), EMA (named in 'Prime Scalper EMA' / 'EMA Cross', settings not shown), Bollinger Bands (named in 'Mean Reversion Bollinger', settings not shown), pre-packaged signal strategies, fixed TP/SL bracket, option scalping
- **Setup:** Select a strategy card in the app's Bolt Trades list and tap 'Apply'; the strategy is overlaid on the 1m NIFTY / option chart and the app shows 'Analyzing Next Entry' until a signal appears.
- **Entry:** Take the trade when the app prints a Buy/Sell marker and a 'Suggested <strike> Call/Put - Trade' button (seen: 'Suggested 23250 Call', 'CE 23300 | 1 Lot', 'PE 23300 | 1 Lot').
- **Stop loss:** App-generated SL line. Example on NIFTY 24MAR 23300 CE: SL 217.98 with entry about 231.45 (derived from P&L -65 at 230.45 with 65 qty), i.e. about 13.5 points. Example on NIFTY spot for a PE trade: SL 23302.99.
- **Target:** App-generated TP line. Example on 23300 CE: TP 246.66 (about +15.2 points, roughly 1:1.1 RR). Example on NIFTY spot for the PE trade: TP 23276.61. Position closed by the app at TP ('Profit +965.25') or manually with the 'Exit' button.
- **Filters:** None visible. Strategy cards show weekly/today's returns, average trades per day and win rate that the user can use to pick a strategy.
- **Testable:** False — Not testable: the signal logic and indicator parameters of the app's strategies are not shown on screen; only the resulting entry/TP/SL lines are visible.
- **Claimed:** On-screen strategy cards (app statistics, not verified): Mean Reversion Bollinger 235.80% weekly returns, 26 trades/day, 45% win rate; Prime Scalper EMA 73.50% weekly returns, 84 trades/day, 46% win rate; Booming Bulls Put SuperTrend 16.29% weekly returns, 4 trades/day, 45% win rate (another screenshot: 40.54% today's returns, 6 trades/day, 86% win rate); EMA Cross 12.57% today's returns, 14 trades/day, 80% win rate; Scalping Pulse by Neeraj -14.15%.
- **Source:** [AI in Options Trading That Actually Works!](https://www.youtube.com/watch?v=ls2sDLoGh4M) [02:21]-[07:28]

## Higher-Timeframe Uptrend (1)
### Gold higher-timeframe uptrend + double bottom / Fib confluence long
- **Style / TF:** intraday · higher timeframe for trend (not legible), lower intraday timeframe for entry (not legible)
- **Indicators / concepts:** Fibonacci retracement, higher-timeframe uptrend, retracement, double bottom, support zone, confluence, strong green candle confirmation
- **Setup:** Higher timeframe is in a clear uptrend (higher highs / higher lows drawn with swing lines). Price has been bullish since the morning and then retraces. On the lower timeframe the retracement forms a clean double bottom at a horizontal support zone that also lines up with a Fibonacci level (chart label: 'Double bottom + Fib Strategy Confluence').
- **Entry:** Buy on a strong green candle confirmation off the second bottom at the support zone.
- **Stop loss:** Red zone of the position box sits just below the double-bottom support zone (exact price not legible).
- **Target:** Green zone of the position box is roughly twice the height of the red zone (about 1:2 risk-reward, visual estimate). Posted fills ran about 6 dollars: 4338.9 to 4344.9. Chart later labelled 'TARGET SMASHED'.
- **Filters:** Trade only in the direction of the higher-timeframe trend; bullish since the morning session. No time or volume filter visible.
- **Testable:** True — htf_up = higher-timeframe swing highs and swing lows both rising; on entry timeframe: after a pullback from the session high, find two swing lows within a small tolerance of each other (double bottom) near a Fibonacci retracement level of the prior up-leg (level not legible - parameter to assume); enter long at close of a large-bodied green candle after the second low; stop = below the double-bottom low; target = entry + 2 * (entry - stop). Fib level, tolerance, candle-size threshold and timeframes are not shown and must be chosen.
- **Claimed:** Shown fills: XAUUSD buy 2.67 lots 4338.903 -> 4344.904, profit 1,602.27; buy 1.58 lots 4338.869 -> 4344.891, profit 951.48 (15 Dec 2025). Post text: 'Gold Final Target Smashed'.
- **Source:** [#trading Monday GOLD & NIFTY](https://www.youtube.com/watch?v=MAWeytPo9Pw) [00:18-00:53]

## Strong Rejection (1)
### Gold 5-minute strong rejection short
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** strong rejection, short after rally
- **Setup:** After the earlier rally, price reaches a later high marked with a blue label on the chart (label text not clearly legible). App post reads 'On 5-mins timeframe, price faced strong rejection fro...' (text cut off).
- **Entry:** Short after the strong rejection on the 5-minute chart (exact trigger not shown).
- **Stop loss:** Not legible; red zone above entry on the position box.
- **Target:** Not legible; post reports 'Gold Target Hit' and '65++ Pips down From our Entry'.
- **Filters:** None visible.
- **Testable:** False — Not testable as shown: the rejection level and trigger are cut off on screen and no stop/target prices are legible.
- **Claimed:** '65++ Pips down From our Entry' (app post at 05:14 PM).
- **Source:** [#trading Monday GOLD & NIFTY](https://www.youtube.com/watch?v=MAWeytPo9Pw) [01:16-01:26]

## Turning Points (1)
### Turning-point zone rejection (4th touch with HPR/LPR)
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** turning points, support/resistance zone, supply/demand zone, higher price rejection candle, lower price rejection candle, power candle
- **Setup:** On 15m determine trend/bias (which highs/lows have not been broken for a long time). On 5m find turning points (swing reversals) and draw a rectangle zone starting from a candle body and extending to cover the wick. A zone needs at least 2 touches ('ok'), 3 touches is 'good/best', 4 is very good; 5+ touches means consolidation/sideways. A turning point that does not align with any other is ignored.
- **Entry:** On the next touch of the zone (e.g. 4th touch after 3 confirmed), short at a resistance zone only if an HPR candle (upper wick rejection, ideally red with body - wick+body 'bonus candle') forms; buy at a support zone only if an LPR candle (lower wick rejection) forms. No confirmation candle = no trade (setup not considered failed).
- **Stop loss:** Beyond the rejection candle/zone with extra buffer; do not keep stops tight - e.g. if structure needs 5.2 give 6.2, if 6.5 give 7.5-8 (gold $ points).
- **Target:** Minimum 1:2 RR (standard); better target is the next turning-point level/zone in the trade direction (examples reached 1:2.5 and 1:5). Bigger targets fill slowly.
- **Filters:** Trade in direction of 15m bias where possible; skip dojis/unclear candles; say no to ~80% of possible trades; avoid confusing/choppy structure.
- **Testable:** True — Detect swing pivots on 5m (e.g. fractal n=2); cluster pivots whose body-to-wick ranges overlap into zones; require >=3 pivots in cluster; on next touch, short if candle upper_wick > k*body and close < zone_low-ish (HPR), long if lower_wick > k*body (LPR); SL = candle extreme + buffer (~20%); TP = max(2R, next opposite zone).
- **Claimed:** Speaker says a rejection candle at the top gives target roughly 8 out of 10 times vs ~6 out of 10 for other candles (illustrative, not measured).
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [27:29]-[35:37], [36:38]-[37:39]

## Sideways Range (1)
### Range ping-pong
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** sideways range, HPR, LPR
- **Setup:** Market making neither higher highs nor higher lows, stuck in a range.
- **Entry:** Short at range top on an HPR candle; buy at range bottom on an LPR candle. If late, take the next (second) confirming candle.
- **Stop loss:** Not specified beyond general 'beyond the candle with buffer' rule.
- **Target:** Not explicitly stated (implied opposite side of range).
- **Filters:** If structure is erratic/unclear, skip.
- **Testable:** True — Define range via N-bar high/low with no new HH/HL; at range high + upper-wick rejection go short, at range low + lower-wick rejection go long; TP opposite boundary.
- **Claimed:** None
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg&t=1159s) [19:19]

## Higher High (1)
### Structure-break breakout with power candle
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** higher high, higher low, break of structure, change of character, power candle
- **Setup:** Structure must be fixed first: after a downtrend, do not buy the first break; wait for a higher high then a confirmed higher low (uptrend). For downtrend, LH/LL. Bias from 15m (5m structure fails often, 15m rarely).
- **Entry:** Once structure is clear, enter on breakout of the swing level only if the breakout candle is a big-body power candle (green for buy, red for sell). Alternatively buy at the higher low / short at the lower high.
- **Stop loss:** Below 2-3 candles below the breakout (one candle can also work, but don't be stingy).
- **Target:** Not explicitly stated for this example (general 1:2 standard).
- **Filters:** Don't sell after a crash into lower lows - 'always short at lower high'; skip unclear structure.
- **Testable:** True — Track swing highs/lows; uptrend if last swing high > prior and last swing low > prior; enter long when close > last swing high and candle body/range > 0.6; SL = min(low of last 3 bars); TP = 2R.
- **Claimed:** None
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [20:20]-[21:22], [25:28]

## Triple Top (1)
### Special triple top / triple bottom
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** triple top, triple bottom, turning points, double top trap
- **Setup:** Double top/bottom is considered unreliable (market often takes out double-top sellers); wait for a third top (or third bottom).
- **Entry:** Sell at the third top touch (point 1) or on the pullback/lower-high after it (point 3); do not sell late after the breakdown (point 2). Mirror for triple bottom buy.
- **Stop loss:** Above the third top (stated as good stop placement at points 1 and 3); exact rule not given.
- **Target:** Not specified.
- **Filters:** Pull back preferred rather than chasing.
- **Testable:** True — Detect three swing highs within tolerance band; short on rejection candle at 3rd high, SL above max high, TP 2R.
- **Claimed:** Called 'the best chart pattern'; no numbers.
- **Source:** [How to Read Charts Like a Professional Trader?](https://www.youtube.com/watch?v=mb0AeY9YyPg) [37:39]-[39:40]

## Falling Window (1)
### Falling Window bearish continuation
- **Style / TF:** swing · 
- **Indicators / concepts:** Falling Window, gap down, bearish continuation, candlestick pattern
- **Setup:** Bearish continuation pattern (caption); a prior downtrend is implied by 'continuation' but not stated.
- **Entry:** Not shown. Pattern: two candles (any basic type, long or short, not a Four-Price Doji) with a price gap between the first candle's low and the second candle's high.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Neither candle may be a Four-Price Doji (open=high=low=close).
- **Testable:** True — gap = high < low[1]; not_4p_doji = not (open==high==low==close) for both bars; signal = gap and not_4p_doji -> bearish continuation
- **Claimed:** None
- **Source:** [Falling Window Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=mbe5QvhHncc) [00:02]-[00:13]

## Equal High Liquidity (1)
### Equal-high liquidity sweep into supply zone - short
- **Style / TF:** intraday · 2m, 3m, 5m
- **Indicators / concepts:** equal high liquidity, liquidity sweep, supply zone, rejection
- **Setup:** A prior high / equal highs marked with a horizontal blue line; a blue supply box drawn just above it. Price spikes up through the equal highs into the box.
- **Entry:** Short after the spike is rejected and price falls back below the swept level (visually: red candles after the wick into the box).
- **Stop loss:** Above the supply box / spike high (red risk area of the position tool).
- **Target:** Lower level marked by a horizontal line / start of the impulse; 'Target Hit' label shown. Approx 1:1 to 1:2 shown on tool.
- **Filters:** Shown on Gold (XAUUSD 2m, GC1! 5m) and Crude (CL1! 3m) during the evening session (about 17:00-19:00 chart time).
- **Testable:** True — eq_high = max(high[-N:-k]) where two+ highs within tolerance; if high > eq_high and close < eq_high on same/next bar: short at close, SL = bar high + buffer, TP = entry - 1.5*(SL-entry). Zone placement in video was discretionary.
- **Claimed:** Every shown trade ended 'Target Hit' / profit screenshots; selective recap, not a win rate.
- **Source:** [Best Trading Setups of This Week || Trade Logic Series](https://www.youtube.com/watch?v=mn4Ojw5Tno8) [00:35]-[00:51], [01:51]-[02:01], [05:17]-[05:27], [06:07]-[06:17]

## Event Volatility (1)
### Budget Day long straddle/strangle on BankNifty weekly options
- **Style / TF:** intraday · 15m, 1h, 1d
- **Indicators / concepts:** event volatility, long straddle, long strangle, trendline, breakout
- **Setup:** Budget day (event day) with expectation of a large directional move, based on prior Budget Day 2021 big candle.
- **Entry:** Bought both CE and PE at strikes 38300 and 38700 (BANKNIFTY 03 Feb 2022 expiry), 500 qty each; avg prices ~700.81 (38300 CE), ~679.47 (38300 PE), ~691.75 (38700 CE), ~702 (38700 PE). Timing of entry not visible.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Event day (Union Budget).
- **Testable:** False — Options position on an event date; requires option premium data, not OHLCV of the index.
- **Claimed:** Portfolio screen shows total P&L +71,707.50 at [01:06]; title nevertheless calls the strategy 'failed' due to sideways market.
- **Source:** [Budget Day Strategy Failed || Sideways Market || Part of Process || Booming Bulls](https://www.youtube.com/watch?v=MsRz6RBt1sE&t=66s) [01:06]

## Dark Cloud Cover (1)
### Dark Cloud Cover with third-candle confirmation
- **Style / TF:** swing · 
- **Indicators / concepts:** dark cloud cover, candle midpoint, bearish confirmation
- **Setup:** Candle 1: relatively large bullish candle. Candle 2: relatively large bearish candle that opens above candle 1 (diagram: above its close) and closes below candle 1's midpoint.
- **Entry:** Not shown explicitly. Text says look for price to continue lower on the next (third) candle for bearish confirmation.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Both candles relatively large (not quantified).
- **Testable:** True — bull = close[2]>open[2]; mid = (open[2]+close[2])/2; bear = close[1]<open[1] and open[1]>close[2] and close[1]<mid and close[1]>open[2]; confirm = close[0]<close[1] (or low[0]<low[1]). Signal = bull and bear and confirm. Size threshold for 'relatively large' to be chosen by tester.
- **Claimed:** None
- **Source:** [Dark Cloud Cover Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=Mt-9Fn7RlTI) [00:04-00:13]

## Fakeout (1)
### Failed breakout (wick above resistance, close back below) warning
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** fakeout, failed breakout, wick rejection, trapped traders, liquidity
- **Setup:** Price trades above resistance intrabar.
- **Entry:** No trade entry stated. Spoken: if price goes above resistance but the candle closes back below it, this can be a failed-breakout signal; entering only by seeing the wick can be risky. The example then drops well below the level.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Captions also show a range case: long entry just above range resistance, price comes back into the range, breakout buyers are trapped and their entries become liquidity.
- **Testable:** True — Flag bar where high > R and close < R as failed breakout; use as a filter to block long breakout entries, or study forward returns after the flag. No short rule given, so any short entry/stop/target must be parameterised.
- **Claimed:** None
- **Source:** [Breakout vs Fakeout: How to Identify a Real Breakout and Avoid Traps!](https://www.youtube.com/watch?v=Mu5LM_akbrI) [00:19]-[00:29], [00:54]-[01:02]

## Inverted Hammer (1)
### Inverted Hammer bullish reversal
- **Style / TF:** swing · 
- **Indicators / concepts:** Inverted Hammer, candlestick pattern, long upper shadow, downtrend, bullish reversal
- **Setup:** Candle must form at the end of a downtrend (caption).
- **Entry:** Not shown. Candle as drawn: small green body, long upper wick (about the body height or longer), no lower wick.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Downtrend context only; how the downtrend is measured is not shown.
- **Testable:** True — body = abs(close - open); upper = high - max(open, close); lower = min(open, close) - low; inv_hammer = upper >= k1*body and lower <= k2*(high - low); downtrend = close[1] < sma(close, n)[1] (definition of downtrend and k1,k2,n not given in video); signal = inv_hammer and downtrend -> bullish
- **Claimed:** None
- **Source:** [Inverted Hammer Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=N-Vo-lQyBl0) [00:04]-[00:13]

## Smart Money Positioning (1)
### COT speculator positioning as directional bias
- **Style / TF:** positional · 1w
- **Indicators / concepts:** COT report (CFTC) large speculator long/short contracts, smart money positioning, net positioning, weekly change, crowded positioning
- **Setup:** Large speculators' long positions rising continuously and short positions falling (weekly bars W1-W6 on screen) on a currency = increasing bullish positioning for that currency (spoken: 'can be' a signal). Bearish mirror not stated.
- **Entry:** Not an entry signal (screen: 'COT Report real-time Entry Signal Nahi', 'entry ke liye nahi' -> 'Bigger Picture'). No entry trigger given.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Spoken: do not look only at long/short numbers; analyse net positioning, the change over previous weeks, and price action together. If most big traders are already heavily positioned in one direction, price need not continue and an opposite move can occur (screen example: 88% long / 12% short, 'heavily positioned').
- **Testable:** False — Needs weekly CFTC COT data (non-commercial long/short) aligned to Friday release with Tuesday data date; not derivable from OHLCV. Could be tested as a bias filter if COT data is added: netSpec rising N weeks -> long-only bias; netSpec share above a crowded threshold -> crowded flag.
- **Claimed:** None; screen says 'a signal - not a guarantee'.
- **Source:** [COT Report Explained 🔥 How to Track Big Traders in Forex Market | Smart Money Strategy](https://www.youtube.com/watch?v=nMtuWBHI1I8) [00:22]-[00:52]

## Horizontal Range (1)
### Range-low reclaim long on gold (visual example)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** horizontal range, support line, liquidity sweep below range low, risk-reward position tool
- **Setup:** Gold 5m: two white horizontal lines mark a range; price dropped below the lower line then rallied back above it.
- **Entry:** Long position tool drawn at/near the lower white line / blue line after the rally back above it (exact trigger not shown).
- **Stop loss:** Red box just below the entry line (size not readable).
- **Target:** Green box up to near the upper area of the range (ratio not readable).
- **Filters:** None shown.
- **Testable:** False — Lines are hand-drawn and the trigger is not shown; a generic version would be: range = prior swing high/low; long when price closes back above range low after trading below it; SL below sweep low; TP near range high.
- **Claimed:** Exness closed-trades table shows several winning closes (+1,254 to +3,404 USD each) and total P/L about +16k USD on Jun 30.
- **Source:** [Trades of the Day🚀 #trading](https://www.youtube.com/watch?v=NQ6nI7uAbew) [00:16]-[00:40]

## Breakout Of Horizontal Level (1)
### BANKNIFTY breakout long with R:R box (visual only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** two moving-average-type lines (red and cyan, settings not shown), breakout of horizontal level, risk-reward box, higher time frame respect, patience for quality setup
- **Setup:** Price consolidates, then rallies through a horizontal blue level with price above the moving-average lines (as seen on chart).
- **Entry:** Not stated; long box drawn starting near the breakout area.
- **Stop loss:** Red zone below entry (exact level not readable).
- **Target:** Green zone above entry, visibly larger than the red zone (approx. 2R+ by eye); exact level not readable.
- **Filters:** Tweet: respect the higher time frame. Traded via BANKNIFTY 36500 CE (21 Apr expiry).
- **Testable:** False — Not testable: entry, stop, target and MA settings are not specified; only a drawn R:R box is visible.
- **Claimed:** Positions screen P&L +16,90,180.00 on the trade.
- **Source:** [The Reward of Patience! Waiting for Quality Setups ✅ || Booming Bulls #shorts](https://www.youtube.com/watch?v=NvNgrBzi_WA&t=8s) [00:08]

## Reversal Candle (1)
### Hammer / reversal candle at the low after a decline
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** reversal candle, hammer candle, swing low, downtrend exhaustion
- **Setup:** Price has been falling (drawn downtrend line) and reaches a low.
- **Entry:** A hammer-type reversal candle (small body near the top, long lower wick) forms at the low; drawn arrow implies a long from there. Exact trigger (candle close, break of its high) not shown.
- **Stop loss:** Not shown.
- **Target:** Not shown; example arrow runs from the low back up to the prior swing area.
- **Filters:** Only after a down move; candle must be at the low.
- **Testable:** True — On 5m bars: prior N-bar decline (e.g. close < close[N]); hammer = lower_wick >= 2*body and upper_wick small, low = lowest(low, N); long on next bar open or on break of hammer high; stop/target must be assumed (e.g. below hammer low, fixed R).
- **Claimed:** None
- **Source:** [How to use Reversal Candle in Trading? #trading](https://www.youtube.com/watch?v=oDAbyG_ZKjU) [00:01-00:36]

## Risk/Reward Ratio (1)
### High risk-reward long on gold after level break
- **Style / TF:** intraday · 
- **Indicators / concepts:** risk/reward ratio, horizontal level, tight stop
- **Setup:** Visible only: XAUUSD chart where price has broken above a blue horizontal level after a prior swing.
- **Entry:** Long at/near the blue horizontal level after the breakout candle (position-tool entry line); exact trigger not stated.
- **Stop loss:** Small red stop zone just below the entry level (label 'Stop: 2.28 ...' partly readable).
- **Target:** Large green target zone far above entry; the RR label is not readable but the target is many times the stop distance.
- **Filters:** None visible.
- **Testable:** False — Not codable as shown: level selection, timeframe, entry trigger and RR value are not readable/explained without audio.
- **Claimed:** Broker panel shows open P/L of +3,917.32 USD on the gold position (single trade).
- **Source:** [Low capital isn't the issue. High RRR and quality setups grow small accounts. #trading #gold](https://www.youtube.com/watch?v=OFp56xKfktQ) [00:19-00:40]

## Risk-Reward Ratio (1)
### Favorable risk-reward with small, fixed stop (discretionary SMC-style trades)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** risk-reward ratio, defined stop-loss, process over outcome
- **Setup:** Discretionary setups on Gold and Bitcoin; exact entry condition not shown on screen.
- **Entry:** Not specified on screen; entries shown as already-placed long/short positions with risk (red) and target (green) boxes.
- **Stop loss:** Small, pre-defined stop above/below entry (one Gold trade labeled 'SMALL SL'); SL was hit on the BTCUSDT trade.
- **Target:** Target set to give high reward-to-risk (risk/reward box shows ratios such as ~6.7:1 on the Gold trade).
- **Filters:** None shown.
- **Testable:** False — Entry trigger not defined from the frames; only post-hoc R:R boxes are visible, so the rule cannot be coded from OHLCV alone.
- **Claimed:** No explicit win-rate; narrative is that some trades lose (SL hit, 'very bad day') but the process wins overall. Winning Gold trade shows profits 6,820 and 12,610 (account currency).
- **Source:** [Trading isn't about being right but about trusting a proven process.](https://www.youtube.com/watch?v=ojXFUd2JiOQ) [00:00]-[00:53]

## Resistance Breakout (1)
### Horizontal level / trendline breakout watchlist (visual only)
- **Style / TF:** swing · 15m, 1h, 1d
- **Indicators / concepts:** horizontal support/resistance, trendlines, Fibonacci levels (Dow chart), resistance breakout, descending trendline, rising trendline support, neckline
- **Setup:** Charts show price approaching or crossing a drawn horizontal resistance (TATA CONSUMER 15m neckline, GRASIM 15m level, BANKNIFTY 1h box) or a descending trendline (BANKNIFTY 1h, LIC HOUSING 1D); BHARTI AIRTEL 1D sits on a rising trendline.
- **Entry:** Not stated on screen (audio pending); drawings imply buying on breakout above the marked level.
- **Stop loss:** Not shown.
- **Target:** On NIFTY 1h an arrow points from a mid level to the next upper resistance line; no numeric targets readable.
- **Filters:** None visible.
- **Testable:** False — Levels are hand-drawn and the rules are not stated; would need audio to define. A generic version (close > prior swing-high level) is not attributable to this video.
- **Claimed:** None
- **Source:** [Market Analysis || Nifty Analysis || Swing Trades || Booming Bulls New Video || Anish Singh Thakur](https://www.youtube.com/watch?v=oKKLE47I1_A) [01:06]-[05:18]

## W Pattern (1)
### W pattern (double bottom) neckline breakout with retest
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** W pattern, double bottom, neckline, breakout, retest
- **Setup:** Price drops, bounces to a middle peak, falls again to a second low near the first, forming a W; neckline drawn horizontally at the middle peak.
- **Entry:** Breakout above the neckline; the drawing shows price breaking above, pulling back to the neckline, then continuing up (arrow points to the second low / retest area).
- **Stop loss:** Not readable on screen; sketch at 01:24 labels '2 SL' and '-3 S' near the neckline area, meaning unclear without audio.
- **Target:** Not stated on screen.
- **Filters:** Not stated.
- **Testable:** True — Find two swing lows within x% of each other separated by a swing high; neckline = that swing high; long on close > neckline (optionally after retest touching neckline); stop below second low. Tolerances not given in video.
- **Claimed:** None
- **Source:** [Symmetrical Triangle Breakout || Technical Setup || Live Trading || Booming Bulls](https://www.youtube.com/watch?v=OoilOgjzUdQ) [00:53-03:14]

## Power Candle (1)
### Special candles: power candle and price-rejection (LPR/HPR) candle
- **Style / TF:** intraday · 
- **Indicators / concepts:** power candle, big body candle, rejection candle, pin bar, lower price rejection (LPR), higher price rejection (HPR), support / resistance level
- **Setup:** A horizontal level is drawn (wavy line); buy-side candles appear at/around a lower level, sell-side candles below an upper level.
- **Entry:** Buy signals: green candle with a large body and small wicks ('Power Body'), or LPR candle with small green body at the top and long lower wick ('wick', 'Pin bar'). Sell signals: red large-body candle ('Seller ka power'), or HPR candle with long upper wick into the level and small red body at the bottom. Exact entry trigger not shown.
- **Stop loss:** Not shown (audio pending).
- **Target:** Not shown (audio pending).
- **Filters:** Captions say only these two candle types matter for trading decisions ('Sirf do candle ki', 'baaki sab bekaar').
- **Testable:** True — power_bull = close>open and body >= 0.7*range; power_bear = close<open and body >= 0.7*range; LPR = lower_wick >= 2*body and upper_wick small and low touches support; HPR = upper_wick >= 2*body and lower_wick small and high touches resistance. Thresholds and level definition are not given and must be chosen.
- **Claimed:** None
- **Source:** [Day 65: Power Candle And Rejection Candle Explained](https://www.youtube.com/watch?v=p8Ywu5jvTUI) [00:08]-[00:52]

## Inside Bar (1)
### Inside bar range (BANKNIFTY daily)
- **Style / TF:** intraday · 1d, 15m
- **Indicators / concepts:** inside bar, mother bar range, support/resistance levels
- **Setup:** Daily candle whose high and low are fully inside the preceding candle's high and low (on-screen definition).
- **Entry:** Not stated on screen; levels around the inside/mother bar range and prior swing levels are drawn for the next session (BANKNIFTY 39272.90 above, 38961.40 dashed, 38638.65 below).
- **Stop loss:** Not shown.
- **Target:** Not shown; next purple levels (39604.25 above, 38288.15 below) drawn as possible references.
- **Filters:** None shown.
- **Testable:** False — Inside bar detection is codable (high < high[1] and low > low[1]) but the trade trigger, stop and target are not stated without audio.
- **Claimed:** None
- **Source:** [Inside Bar Candlestick - Banknifty Today || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=Pc2aDxd6XJA) [02:29]-[03:10]

## Daily Support Breakdown (1)
### Daily support breakdown + 4H bearish FVG + 15m head-and-shoulders breakdown short with half-candle stop
- **Style / TF:** swing · 15m, 4h, 1d
- **Indicators / concepts:** daily support breakdown, bearish fair value gap (4H), head and shoulders neckline break (15m), stop above 50% of entry candle, small stop / large target, multi-timeframe alignment
- **Setup:** Daily chart: price closes down through a marked horizontal support zone ('Crucial Support Breakdown on Daily TF'). 4H chart: a bearish fair value gap is left overhead ('FVG-ve on 4H Timeframe').
- **Entry:** Short when a 15-minute candle breaks down through the neckline of a head-and-shoulders pattern ('Clean Head & Shoulders Breakout on 15mins TF'). Example fill: sell at 4,619.147.
- **Stop loss:** Just above the 50% (midpoint) of the entry candle.
- **Target:** No fixed rule on screen; 'Small SL, Bigger Target' with a large target box on the position tool. Example exit 4,225.179, about 394 points (8.53%) below entry; label 'ALL TARGETS SMASHED 400$++ Move Captured'.
- **Filters:** Higher-timeframe bearish context required (daily breakdown and 4H bearish FVG) before taking the 15m pattern.
- **Testable:** True — daily: close < lower bound of a support zone built from prior swing lows (zone definition must be chosen); 4h: bearish FVG exists where low[i-1] > high[i+1] and price is below it; 15m: detect head-and-shoulders via three pivot highs (middle highest, shoulders roughly equal) and short on close below the neckline (line through the two pivot lows); SL = (entry_candle.high + entry_candle.low)/2 + buffer; TP = fixed high R multiple or next daily support (not specified on screen).
- **Claimed:** One trade shown: 0.06 lots, +2,363.81, move of 393.968 points (8.53%) from 2026.03.20 14:01:10 to 2026.03.23 06:33:22. No win-rate claim visible.
- **Source:** [Small Capital #trading](https://www.youtube.com/watch?v=peDmV7Uo3FU) [00:30-01:34]

## Bullish Engulfing (1)
### Bullish Engulfing after downtrend
- **Style / TF:** swing · 
- **Indicators / concepts:** Bullish Engulfing, candlestick pattern, bullish reversal, downtrend
- **Setup:** Pattern must form after a downtrend (caption). Length or definition of the downtrend not shown.
- **Entry:** Not shown. Pattern drawn: red candle, then a green candle whose body is taller than and covers the red body (green opens below the red close and closes above the red open).
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Prior downtrend only.
- **Testable:** True — prev_red = close[1] < open[1]; cur_green = close > open; engulf = open <= close[1] and close >= open[1]; downtrend = close[1] < SMA(close, n) or close[1] < close[1+n] (n undefined in video); signal_long = prev_red and cur_green and engulf and downtrend
- **Claimed:** None
- **Source:** [Bullish Engulfing Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=pKjubyD6Y6Q) [00:02]-[00:13]

## Rising Trendline / Channel (1)
### Gold demand-zone + rising trendline confluence long
- **Style / TF:** intraday · 5m, 1m
- **Indicators / concepts:** rising trendline / channel, demand zone, pullback to zone, confluence, multiple take-profit levels
- **Setup:** Uptrend with a rising trendline drawn through higher lows; an impulsive bullish move leaves a demand zone (green box) at its base; price later pulls back into the zone where it meets the trendline.
- **Entry:** Long inside / at the top of the demand zone where it overlaps the rising trendline (shown on 1m chart); exact trigger candle not visible without audio.
- **Stop loss:** Just below the demand zone; position tool shows stop of about 0.144% (6.544 points).
- **Target:** Position tool target about 0.601% (27.320 points), risk/reward 4.17; TP1, TP2, TP3 horizontal levels drawn above, TP2 roughly at the prior swing high, TP3 higher.
- **Filters:** None visible; trade taken in the afternoon session (chart times about 16:30-16:52 on 31 Mar 2026).
- **Testable:** False — Partially codable: detect rising trendline from swing lows and a demand zone = base of an impulsive bullish candle run; enter long when price returns into zone near trendline, SL below zone, TP at ~4R / prior swing high. Zone and trendline drawing rules are discretionary and not stated on screen.
- **Claimed:** Positions panel shows profit 67,840 (title '$67,000 booked live on YouTube from Bali'); three earlier buys lost 3,580, 5,150 and 7,880 before three buys won 22,200, 38,100 and 24,150.
- **Source:** [$67,000 profit in GOLD 💰✨  Patience + strategy = results #trading](https://www.youtube.com/watch?v=Q3yz3jpf3a8) [00:00-00:55]

## Piercing Pattern (1)
### Piercing Pattern after downtrend
- **Style / TF:** swing · 
- **Indicators / concepts:** Piercing Pattern, candlestick pattern, bullish reversal, downtrend, mid-body of prior candle
- **Setup:** Pattern must form after a downtrend (caption). Downtrend not defined.
- **Entry:** Not shown. Pattern drawn: red candle; next green candle opens below the red close and closes above the black line at roughly the middle of the red body, but below the red open.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Prior downtrend only.
- **Testable:** True — prev_red = close[1] < open[1]; mid = (open[1] + close[1]) / 2; signal_long = prev_red and close > open and open < close[1] and close > mid and close < open[1] and downtrend (definition undefined in video)
- **Claimed:** None
- **Source:** [Piercing Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=QgW2EmAMCmA) [00:02]-[00:13]

## Supply Zone At Swing High (1)
### Single intraday short below a swing-high zone with ~2R target
- **Style / TF:** intraday · 
- **Indicators / concepts:** supply zone at swing high, risk-reward 2:1, intraday not scalping
- **Setup:** Price rallied from a low into a recent swing high; a purple horizontal zone is drawn at that high and price starts falling below it. No rule for drawing the zone is stated on screen.
- **Entry:** Short position shown open just below the purple zone (exact trigger not stated).
- **Stop loss:** Above the zone: stop distance 8.924 points (0.21%), risk amount 750.
- **Target:** Target 18.321 points (0.44%) below entry, reward amount 1513.25; risk/reward 2.05.
- **Filters:** Take one planned trade instead of many; hold to the planned RR instead of exiting early.
- **Testable:** False — Zone is hand-drawn and entry trigger is not stated; only the exit geometry is codable: stop = entry + 0.21%, target = entry - 0.44% (RR ~2). Could approximate zone with prior swing high but that is not shown as the rule.
- **Claimed:** None
- **Source:** [Real Trading Is Not About Taking Ten Trades A Day, It’s About Taking The Right Trade 📊](https://www.youtube.com/watch?v=qhvy9vNtmWE) [00:00]-[00:29]

## Mother Candle (1)
### Inside-candle range breakout, skipped if range was pierced by a deep wick (Rule No.2 filter)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** mother candle, inside candles, range breakout, wick outside range, trade filter
- **Setup:** A large mother candle; dashed lines at its high and low; following candles (two, three...) close inside that range.
- **Entry:** Breakout of the mother-candle range (drawn as a strong candle above the range high at 00:52); exact trigger rules are from Rule No.1 in a previous reel and are not shown here.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** If, before the breakout, a candle wicks outside the range (here below the low) and returns inside, measure the excursion from the range edge to the wick extreme; captions indicate about 9 is acceptable but more than about 10 dollars means the breakout trade is avoided (breakout drawn and crossed out with X at 00:55-01:00).
- **Testable:** True — mother = bar with large range; track subsequent bars while close stays within [mother.low, mother.high]. excursion = max(mother.low - min(low), max(high) - mother.high) over the inside phase. On close > mother.high (or < mother.low) signal breakout only if excursion <= threshold (threshold ~10 points as captioned; tune per instrument). Stop/target undefined - test with fixed R multiples.
- **Claimed:** Captions: because of this small rule the win rate is above 60% ('Reasons for a 60%+ win rate').
- **Source:** [Day 37: Inside Candle Breakout With Smart Filter 📊](https://www.youtube.com/watch?v=QTDX-f7_phI) [00:13]-[01:00]

## Bearish Rsi Divergence (1)
### RSI divergence with range-break trigger
- **Style / TF:** intraday · 5m, 15m, 30m, 1h
- **Indicators / concepts:** RSI 14 (close), EMA 200 (close) on the 30m view, VWAP listed on the 30m view, bearish RSI divergence, range high/low lines, range breakout trigger, prior support as target, rising trendline break
- **Setup:** Price makes equal or higher highs while RSI makes lower highs (down-sloping line drawn across RSI peaks; first peak near or above 70). On the 30m Bank Nifty view the highs also sit under the 200 EMA.
- **Entry:** Draw two horizontal lines around the candles forming the divergence top (range high and range low). Trade only when the range is broken; in the examples, short when price breaks the range low. Divergence alone is not an entry (chat text: 'Trigger is draw 2 lines / Create a Range / & Only trade when Range gets Broken').
- **Stop loss:** Not shown on screen.
- **Target:** Not stated. In the Bank Nifty 5m example the move is shown ending at a marked prior horizontal level near 21,560 (earlier swing-high area).
- **Filters:** Shown on higher timeframes for confirmation (15m, 30m, 1h); 200 EMA overhead on 30m. Presenter's comment reply says he traded using price action only.
- **Testable:** True — rsi = RSI(close, 14); find two swing highs H1, H2 within N bars with H2 >= H1 - tol and rsi@H2 < rsi@H1 (bearish divergence); range_high = max(high) and range_low = min(low) of the bars between/around H1..H2; short when close < range_low; (mirror for bullish: lower price lows with higher RSI lows, long when close > range_high). N, tol, stop and target are not defined in the video; candidate target = nearest prior swing level.
- **Claimed:** Viewer messages shown: one reports about 4.5k profit using the strategy, one says it worked on SBI, one claims up to 1:3 risk-reward; one comment reports a loss when trading without the range break.
- **Source:** [How to use Relative Strength Index Divergence Part 2- Trading Strategies- Anish Singh Thakur](https://www.youtube.com/watch?v=qtvzG4TI3HU) [01:27]-[03:15]

## Trading Checklist (1)
### Checklist-based level reaction trade (sell at pre-marked level)
- **Style / TF:** intraday · 
- **Indicators / concepts:** EMA 200, Previous Day High (PDH), Previous Day Low (PDL), FVG, Order Block, trading checklist, pre-marked levels, order block, fair value gap, triple top, triple bottom, directional bias, price action reaction at level
- **Setup:** Before the session: fix the trading time (captions mention market open / market mid), mark levels (OB, triple top/bottom, 200 EMA, FVG, PDL/PDH) and decide a bias (buy or sell).
- **Entry:** Sketch: price falls below a horizontal level, then rallies back up to it; a sell ('S') is marked at the level. Final checklist item: wait for a reaction / price action at the level. No exact trigger candle is shown.
- **Stop loss:** Red box drawn just above the sell point at the level (exact rule not stated on screen).
- **Target:** Arrow drawn downward from the level to a lower target (no RR ratio written).
- **Filters:** Trade only at the pre-set time window; only at pre-marked levels; only in the direction of the pre-decided bias.
- **Testable:** False — Partly codable: levels such as PDH/PDL and EMA200 can be computed (e.g. short when price retests PDL from below after breaking it and closes back below). But bias selection, OB/FVG choice and the 'reaction' confirmation are discretionary and not defined on screen.
- **Claimed:** '3 SL' and '7 TP' circled on the board; captions say 'at least 6 times' and '7 times' (implies roughly 7 targets vs 3 stop-losses out of 10 with a good plan; exact meaning needs audio).
- **Source:** [Day 98: How To Build A Trading Checklist](https://www.youtube.com/watch?v=QzwV4bKol4U) [00:09]-[01:14]

## Point Of Interest (Poi) (1)
### AOI breakout vs reversal (two-scenario plan)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** horizontal supply/demand zone (AOI/POI), point of interest (POI), area of interest (AOI), supply zone, demand zone, breakout, reversal, compression below resistance, new high
- **Setup:** Step 1: mark a POI/AOI (resistance = supply zone, support = demand zone). Step 2: wait for price action at the AOI to decide the type of trade. Breakout case: price makes higher lows and a small range (green line) right under the AOI. Reversal case: price tests the resistance several times and fails.
- **Entry:** Breakout: long once price breaks the AOI and makes a new high ('Breakout done - NEW HIGH'). Reversal: short after rejection at resistance and break of the small swing low under it (red level and down arrow on whiteboard).
- **Stop loss:** Gold chart: long stop below the breakout leg (~4,960); reversal plan stop above the zone. Exact rule not readable.
- **Target:** Gold long target ~4,974 (green box); notes 'Accept if SL / Accept if TGT'.
- **Filters:** None readable.
- **Testable:** True — res = rolling max of high over N bars (or cluster of swing highs within tol). Breakout long: last K bars have rising lows and highs within tol of res, then close > res -> long, SL = recent swing low, TP = 1.5-2R. Reversal short: >=2 swing-high touches of res without close above, then close < last minor swing low -> short, SL above res. After 1R close 50% and move SL to entry.
- **Claimed:** '$12,000 BOOKED' caption on the gold breakout trade.
- **Source:** [How to identify Breakouts in Trading? || Types of Breakouts Explained](https://www.youtube.com/watch?v=r3cbKsUItwM) [01:38]-[02:59], [04:22]-[07:14]

## London Session (1)
### Session selection filter (London trend / New York news-reversal / overlap priority)
- **Style / TF:** intraday · 
- **Indicators / concepts:** London session, New York session, London-New York overlap, liquidity, trend continuation or reversal, news trading (CPI, NFP)
- **Setup:** Choose the trading window by style: a pure trend follower trades the London session (strong trends in EURUSD/GBPUSD often begin after the London open); news/reversal traders trade the New York session (it often continues or reverses the London trend); statistically the highest-probability setups often come in the London-New York overlap window.
- **Entry:** Not shown - no entry trigger is given, only the session to trade in.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Time-of-day/session filter only: London session, New York session, and the London-New York overlap. Exact clock times are not displayed in the frames.
- **Testable:** False — Not a complete strategy: no entry, stop or target rules. Only the session filter is codable (tag intraday bars as London / New York / overlap by timestamp and restrict an existing trend or reversal system to that window; compare range and trend persistence per session). Session hours must be supplied externally because the video frames do not show them.
- **Claimed:** No win-rate claimed. Statistics shown: London = 35% to 40% of global forex volume; overlap = 37% of daily forex volume; 'some studies consider it a 60% peak activity window'; EURUSD average 70 pips -> 120 pips (context of the comparison is spoken, not shown).
- **Source:** [How London and NewYork Session affect the market! #trading](https://www.youtube.com/watch?v=R7lvzz2Npsg) [00:19]-[01:22]

## Ascending Channel (1)
### Rising channel breakdown short (gold 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** ascending channel, channel break, break of structure
- **Setup:** Gold trending up inside a drawn ascending parallel channel; price rolls over at the upper area and moves to the lower channel boundary.
- **Entry:** Short after price closes below the lower channel line (entry box placed right at the break).
- **Stop loss:** Above the breakdown area/last lower high inside the channel (red box above entry).
- **Target:** Horizontal support below (blue line at prior swing low) - labelled 'Target Smashed'.
- **Filters:** None shown.
- **Testable:** True — Fit linear regression channel on last N bars (slope>0); short when close < lower band; stop = recent swing high; target = prior swing low support.
- **Claimed:** 'Target Smashed' label on chart; no win rate.
- **Source:** [Is Gold Entering a New Trend? || Trades of the Week🔥](https://www.youtube.com/watch?v=RNNIKpe2rDs) [03:42]-[04:12]

## Reversal (1)
### Reversal trading at a zone
- **Style / TF:** intraday · 
- **Indicators / concepts:** reversal, demand zone
- **Setup:** Price falls sharply into a shaded horizontal zone ('bhaag raha tha').
- **Entry:** Buy as price turns up from the zone (drawn cross mark on the first upswing; caption 'pe buy kar lete to aapka paisa ban jaata').
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** False — Zone is hand-drawn and reversal confirmation is not defined; would need a zone rule (e.g. prior swing-low range) and a confirmation rule, neither given.
- **Claimed:** None
- **Source:** [Check Out The Related Video Below For The Full Video](https://www.youtube.com/watch?v=rRfTY4FR7BM) [00:33.5]-[00:38]

## Flag (1)
### 15m flag continuation in strong bullish gold
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** flag, continuation
- **Setup:** Strong bullish move stalls into a flag on 15m.
- **Entry:** Wait for a bullish candle; enter at the open of the next candle.
- **Stop loss:** Initial below flag; tightened as price moved.
- **Target:** Not stated; fast target.
- **Filters:** None
- **Testable:** True — after impulse, small-range consolidation (flag); long at next open after bullish close out of flag.
- **Claimed:** 9 lots, ~$8000 booked.
- **Source:** [Gold Trading Analysis for this week || Trade Logic Series](https://www.youtube.com/watch?v=rWBH5R8myU4&t=670s) [11:10]

## Important Resistance Zone (1)
### Flip bias at important resistance (long then short)
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** important resistance zone, support/resistance flip, do not hold a fixed bias
- **Setup:** Price rallies from a low into a marked 'Important Resistance' zone after an earlier long.
- **Entry:** Close longs and sell when price rejects the resistance zone and breaks back below a minor level (sell zone box shown under the resistance).
- **Stop loss:** Red risk box above the sell entry (above the minor broken level); exact value not legible.
- **Target:** Green box down toward the prior lows; sells closed at 3977.76.
- **Filters:** None
- **Testable:** False — Resistance zone is hand-drawn on the chart; exact rejection/entry rule is not stated, so not codable from what is shown.
- **Claimed:** Trade history shown: buys +4,981.70 and -821.50; sells +1,308.20, +2,903.10, +3,367.40 (USD, 1-2 lots XAUUSD).
- **Source:** [#tradinggold](https://www.youtube.com/watch?v=S5SBrAzDJXo) [00:07]-[00:38]

## Horizontal Resistance At Prior Swing Highs (1)
### Failed breakout above intraday resistance line - tight-stop gold short (inferred from drawings)
- **Style / TF:** scalping · 1m, 5m
- **Indicators / concepts:** moving average (single line, period not legible), horizontal resistance at prior swing highs, false breakout / rejection, tight stop / very high RR, demand zone below as destination
- **Setup:** Gold retests the prior intraday highs (horizontal line at about 4,446, first high at 15:56 on 26 Mar '26); a teal demand zone sits lower at about 4,390-4,410.
- **Entry:** Short at about 4,444-4,445 after price spikes above the line (to about 4,455) and closes back below it (exact trigger not stated on screen). Phone shows fills: sell 10 at 4,444.47 and sell 5 at 4,443.98.
- **Stop loss:** 1.361 points (0.031%) above entry on the position tool.
- **Target:** 18.793 points (0.423%) below entry, risk/reward 13.81 (an earlier placement shows 18.078 points / 0.407%, RR 13.28). Phone shows actual exits at about 4,428.63 and 4,426.73.
- **Filters:** None visible. Screen clock reads about 16:56 UTC+5:30 during the pre-trade analysis.
- **Testable:** False — Rules are inferred from drawings, not stated. Sketch only: mark the highest high of the last N bars as resistance; if a bar trades above it and closes back below, short with SL 1.4 points above entry and TP about 13R. The level choice and trigger are discretionary.
- **Claimed:** Caption '$24,000 BOOKED LIVE ON YOUTUBE FROM BALI'; phone history shows profits of about 15,840 and 8,625, total 24,465.00.
- **Source:** [Booked $24,000 in GOLD 💰We’re back with FULL POWER ⚡️](https://www.youtube.com/watch?v=sc5VSSesTl4) [00:06-00:42]

## Market Structure Type 2 (1)
### Type 2 range breakout with FVG retest
- **Style / TF:** intraday · 
- **Indicators / concepts:** FVG, market structure type 2, range / consolidation, breakout, breakdown, fair value gap, retest, news-driven move
- **Setup:** Prior trend (stair-step rise), then a sideways range with clear top and bottom lines.
- **Entry:** Buy case: breakout candle above range top, first green candle makes a new high, next candle pulls back into the FVG, buy there. Sell case: breakdown below range low, sell at the low / on the pullback into the FVG.
- **Stop loss:** Not stated; sketch shows red/green horizontal lines just above/below the FVG zone.
- **Target:** Not stated; sketch shows continuation far beyond the range (new highs on the buy case, deep fall on the sell case).
- **Filters:** Captions associate the breakout with a news/data event.
- **Testable:** True — range_hi = max(high, N); range_lo = min(low, N) with (range_hi - range_lo) small vs ATR; long: close > range_hi, then bullish FVG (low[i] > high[i-2]) formed by the breakout leg; enter limit at FVG top on retrace; short mirror below range_lo. N, range width, stop and target not defined in video.
- **Claimed:** None
- **Source:** [Day 95: Type 2 Market Structure Explained](https://www.youtube.com/watch?v=SE5AzlAsZec) [00:08]-[00:55]

## Falling Three Methods (1)
### Falling Three Methods bearish continuation
- **Style / TF:** swing · 
- **Indicators / concepts:** Falling Three Methods, bearish continuation, counter-trend pullback, candlestick pattern
- **Setup:** Downtrend implied (long candles 'in the direction of the trend' drawn red).
- **Entry:** Not shown. Pattern as drawn: bar1 long red; bars 2-4 small green, each stepping higher, staying within bar1's range; bar5 long red closing below bar1's close.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Trend direction must match the long candles; trend measure not defined.
- **Testable:** True — b1 = close[4] < open[4] and body[4] > k*avg_body; mids = all(close[i] > open[i] and body[i] < body[4] and high[i] <= high[4] and low[i] >= low[4] for i in 1..3); b5 = close < open and body > k*avg_body and close < close[4]; signal = b1 and mids and b5 -> bearish continuation (k undefined; range containment read from drawing)
- **Claimed:** None
- **Source:** [Falling Three Methods Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=SfdhuRLpT3Q) [00:02]-[00:13]

## Relative Strength (1)
### Sector relative-strength breakout (strong sector in a weak market)
- **Style / TF:** positional · 
- **Indicators / concepts:** two moving averages visible on the charts (periods not legible), relative strength, sector rotation, breakout above prior high, all-time-high zone, support level
- **Setup:** Broader market is weak (daily selling, negative news) while a sector index shows strength: it breaks above its previous high / into an all-time-high zone. Examples shown: NIFTY Metal breakout in 2026; NIFTY Pharma breaking its October 2025 high while the broader market was weak.
- **Entry:** No exact entry trigger shown. Implied: favour sectors that have broken out above a prior high; continuation trigger given as a level break (NIFTY Metal above 13,500; NIFTY Pharma above 25,000).
- **Stop loss:** Not stated. Support levels named on screen: NIFTY Metal 12,600 (caption 'abhi 12,600', sentence partly cut off); NIFTY Pharma 23,800 ('support area').
- **Target:** NIFTY Metal: 14,000+ rally possible if 13,500 is crossed. NIFTY Pharma: further upside possible above 25,000 (no number given).
- **Filters:** Avoid fallen/beaten-down sectors; prefer sectors where buying is strong rather than those that are only cheap on valuation. Macro rationale shown: rising inflation -> commodities get expensive -> metal companies/sector outperform; pharma usually stays strong in uncertain markets.
- **Testable:** True — On sector-index OHLCV vs NIFTY: strong = sector close > highest high of prior N bars (new swing/all-time high) while NIFTY close < NIFTY close M bars ago (benchmark weak). Rank sectors by breakout/relative return; long the strong sector (or its large caps) on close above the stated level; exit on close below the named support. N, M and exit rule are NOT given in the video and must be chosen.
- **Claimed:** None
- **Source:** [NIFTY METAL & PHARMA = Next Big Move? | Best Sectors to Watch](https://www.youtube.com/watch?v=SFkx5FK3NmM) [00:13]-[01:39]

## Pullback To 0.5-0.618 Retracement (1)
### Fib 0.5-0.618 pullback long with 1-minute consolidation breakout (inferred from drawings)
- **Style / TF:** scalping · 1m, 15m
- **Indicators / concepts:** Fibonacci retracement, pullback to 0.5-0.618 retracement, support zone, consolidation breakout, tight stop / high RR, risk-free (breakeven) stop
- **Setup:** Earlier same-day impulse up (4,375.592 low to 4,475.510 high); price retraces into the 0.5 (4,425.551) to 0.618 (4,413.761) retracement area above a blue horizontal support zone and starts making higher lows.
- **Entry:** Long around 18:00-18:01 on the 1m chart at roughly 4,427-4,430 as price lifts out of a small sideways cluster above a teal demand box (exact trigger not stated on screen).
- **Stop loss:** 2.063 points (0.047%) below entry, under the consolidation lows (position tool). 'Risk Free' label on the zone suggests the stop was later moved to entry.
- **Target:** 16.251 points (0.367%) above entry; risk/reward ratio 7.88 on the position tool. A teal resistance band at the prior swing high sits about halfway to target.
- **Filters:** None visible. Trade taken about 18:00 chart time on 27 Mar '26.
- **Testable:** False — Rules are inferred from drawings, not stated. Sketch only: find intraday swing low->high, wait for retrace into 0.5-0.618, on 1m enter on break of a tight N-bar range high, SL below range low, TP = 7.9R. Swing selection and range definition are discretionary.
- **Claimed:** Caption: 'TARGET HIT!' and '$6,000 BOOKED LIVE ON YOUTUBE FROM BALI'; measured move 16.539 points (0.37%) in 23 bars / 23 minutes.
- **Source:** [$6000 Booked live on YouTube🚀](https://www.youtube.com/watch?v=sksMOFALc-E) [00:07-00:42]

## News-Driven Selling (1)
### Short on retest after news selling (chart example only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** news-driven selling, retest, trap
- **Setup:** Chart labels a sharp spike/sell-off as 'News selling'; price then returns to the area.
- **Entry:** Short at the retest labelled 'Retest with trap' (exact trigger not stated on screen).
- **Stop loss:** Red zone of the position tool sits just above the retest area (exact rule not stated).
- **Target:** Green zone extends well below entry, larger than the risk; caption fragment 'two lena hai' hints at a 2R target (unconfirmed).
- **Filters:** News event context.
- **Testable:** False — Not testable: trap/retest definition and news timing are only drawn on a single chart; no rule stated.
- **Claimed:** None
- **Source:** ["How Do You Hold Your Trades Longer?" || My Answer](https://www.youtube.com/watch?v=STrODzhtQMg&t=0s) [00:00]

## Uptrend (1)
### Sniper entry: buy at lower demand zone after support stop-hunt in uptrend
- **Style / TF:** swing · 
- **Indicators / concepts:** uptrend, support, stop-loss hunting, liquidity, demand zone / prior base, wait for pullback
- **Setup:** Trend is positive (strong rally from an earlier base). Price consolidates above a support level that is tested multiple times, so stop-losses accumulate just below it. Price then breaks below that support (stop-hunt / liquidity grab).
- **Entry:** Do not sell the support break. Wait for price to drop into the lower zone marked from the earlier consolidation/base (orange zone) and enter long when price bounces from it (drawn upward arrow at the zone).
- **Stop loss:** Not shown on screen (audio pending).
- **Target:** Not shown on screen (audio pending).
- **Filters:** Only when overall trend is positive ('Trend = +ve' written). Setup described as rare.
- **Testable:** True — Uptrend filter: close > SMA(close,100) or higher highs. Detect base zone B = range of a tight consolidation before a large impulse (e.g. impulse > 3*ATR). Detect support S = level with >=3 swing-low touches in a later range above B. Trigger: close < S (stop-hunt). Then wait: if low enters zone B [B_low,B_high] and a bullish candle closes back above B_high (or prior candle high) -> long. SL/target must be chosen by the tester (e.g. below B_low, 2R) since none is shown.
- **Claimed:** On-screen: 'Bahut rarely banta hai, but banta hai to hum paise banate hain' (forms rarely, but when it forms we make money). No figures.
- **Source:** [How to find a Sniper Entry? Let’s learn today!](https://www.youtube.com/watch?v=SZMabgLYzwE) [00:12]-[01:12]

## Breakout And Retest (1)
### VWAP dynamic support/resistance breakout-retest
- **Style / TF:** intraday · 3m, 5m, 15m
- **Indicators / concepts:** VWAP (no bands), breakout and retest, dynamic support/resistance, role reversal, key level
- **Setup:** Price near VWAP at an important level/zone. Market opens at the level and does NOT sweep liquidity below it.
- **Entry:** Do not enter on the direct breakout. Enter on the retest: when price retests the zone and holds above VWAP (VWAP acting as support, previously resistance), buy. Mirror for sells: breakdown then retest below VWAP, sell.
- **Stop loss:** Not explicitly stated.
- **Target:** Not explicitly stated for this mode; breakeven after price moves 50% to target (his practice).
- **Filters:** Buy only if price above VWAP; sell only if below VWAP. When price is close to VWAP use retest/breakout entries; when far from VWAP use VWAP as target instead.
- **Testable:** True — vwap = session VWAP; level = prior S/R (e.g. prev day high/low). Long when close breaks above level, then a later bar's low touches level/VWAP zone and closes above both with no prior sweep below level; SL below retest low; move SL to entry at 50% of target.
- **Claimed:** Said to have 'a good win rate' (no number).
- **Source:** [How to Use VWAP for Intraday Trading? || Beginner's Guide](https://www.youtube.com/watch?v=T04vDiuAG4w) [01:00]-[03:02]

## Consolidation Base (1)
### Tight-stop long on gold from a consolidation base (observed trade, rules not shown)
- **Style / TF:** swing · 4h
- **Indicators / concepts:** consolidation base, tight stop under range, high reward-to-risk, breakout continuation
- **Setup:** As seen on screen only: price moves sideways in a narrow range for several sessions; the entry line sits inside that range.
- **Entry:** Long XAU/USD at 4,206.248 (0.38 lots). The trigger for the entry is not visible.
- **Stop loss:** 4,200.280, about 5.97 USD below entry, just under the range (shown as -226.78 USD).
- **Target:** 4,390.767, about 184.5 USD above entry (shown as +7,011.72 USD); roughly 31:1 reward-to-risk computed from the on-screen figures.
- **Filters:** Not shown.
- **Testable:** False — Only a single example trade with levels is visible; the entry condition is spoken, not shown. A rough proxy could be coded (N bars of low-range consolidation, buy near the range low with a stop just below it and a fixed large RR target) but that would be an assumption, not the stated rule.
- **Claimed:** On-screen only: open trade +2,770 to +2,821 USD floating on 0.38 lots; terminal Total P/L +2,749 to +2,887 USD; account balance shown as about 74,600 USD. No win-rate claim visible.
- **Source:** [Weekend Live Trading done right✅ #trading](https://www.youtube.com/watch?v=t0rMG9RnoxU) [00:29]-[00:49]

## Supply/Demand Zone (Drawn Rectangle) (1)
### Drawn zone + projected directional move on Gold (discretionary)
- **Style / TF:** swing · 1d, 15m
- **Indicators / concepts:** supply/demand zone (drawn rectangle), price projection, enter on new high, move to risk-free
- **Setup:** Gold at a pre-marked rectangle zone around 5,020 on the daily chart; a directional move projected from the zone.
- **Entry:** Telegram text shows 'Enter on a New High' (buy side); the daily annotation also projects a downward move. Exact trigger not fully specified on screen.
- **Stop loss:** Not shown numerically; Telegram note says 'Will be out if it goes below the Blue line' (trail/invalidation below a drawn line).
- **Target:** Not numerically shown; claimed '130++ pips up from the entry' and 'Gold Final Target Smashed, 200++ Pips captured'.
- **Filters:** None stated beyond the marked zone.
- **Testable:** False — Not testable from OHLCV alone: entry relies on hand-drawn zones/lines and a discretionary 'new high' trigger with no defined parameters; direction shown is ambiguous (daily annotation projects down, Telegram text says buy on new high).
- **Claimed:** '130++ pips up from the entry'; 'Gold Final Target Smashed ... 200++ Pips captured'; Gold 15m shown at -5.83% on 19 Mar 2026.
- **Source:** [Spoke about Gold in my last Trade Logic series… and that’s exactly how it played out.](https://www.youtube.com/watch?v=t9OvsxQiAPc) [00:00.0]-[00:41.0]

## Wick Rejection At Highs (1)
### Sell below the breakdown candle after a wick rejection at highs (as captioned)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** volume, wick rejection at highs, candle low break, support zone, break-even stop
- **Setup:** Price rallies into highs and prints a long upper-wick rejection (circled in red); a support zone (brown box) lies below; captions mention very high volumes.
- **Entry:** Captions: 'okay, below this candle' and 'this candle broke' - sell when price breaks below the marked candle (blue dot / horizontal line drawn at that candle).
- **Stop loss:** Position tool stop above entry: 3.132 points (0.08%) on trade 1; 73.50 (0.267%) on trade 2. Later caption mentions moving to break-even.
- **Target:** RR 6.29 on trade 1 (target near lower blue line); trade 2 target 209.50 (0.762%), RR 2.85.
- **Filters:** High volume mentioned; no time filter stated (trades around 20:30-21:30 chart time).
- **Testable:** False — Setup is only partly visible from fragmentary captions. A possible approximation: after a bar with upper wick > 2x body near a recent high, short when close < low of the signal/breakdown candle, stop above swing high, target = 6 x risk. The exact candle selection and volume condition are not stated.
- **Claimed:** Overlay: '$18,000+ booked live on YouTube'; open P&L shown up to +20,045.
- **Source:** [$18000 dollars booked live on youtube🚀 #trading](https://www.youtube.com/watch?v=TN-H3lU_erI) [00:02.5]-[00:34]

## Volume-Based Liquidity (1)
### Long after liquidity sweep of prior-session Value Area Low, target Value Area High
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fixed Range Volume Profile (VAH / VAL, value area 70%), volume-based liquidity, value area high, value area low, liquidity sweep, session range
- **Setup:** Session breaks on; FRVP drawn over the previous session (rows 24, value area volume 70); only VAH and VAL lines shown and extended into the next session as liquidity levels.
- **Entry:** Long when price trades below the VAL line (sweep) and turns back up; tool placed at the sweep candle around the line (00:50-00:56, captions 'Simple liquidity ka sweep hua hai').
- **Stop loss:** Below the sweep low; one version shows stop 17.3 (0.429%) with R:R 1, a tighter version shows stop 7.8 (0.196%) with R:R 2.19.
- **Target:** Shown as 17.3 (0.429%) in the first drawing; a second drawing runs to the upper horizontal line captioned 'Value Area High ko' and 'target hit', about 45 dollars.
- **Filters:** None shown besides using the prior session's profile; exact session window (caption 'shaam ke 4 baje') not confirmed.
- **Testable:** True — On 5m bars, for each session compute volume-at-price from bar volume binned by typical price (24 rows) and derive the 70% value area (VAH, VAL). Next session: if low < VAL and close > VAL (sweep + reclaim), go long at close; stop = sweep low (minus buffer); target = VAH (or fixed R multiple). Approximate profile since true tick volume-at-price is unavailable.
- **Claimed:** Example trade marked 'target hit', caption '45 dollars'; one drawing shows Closed P&L 17.3 at R:R 2.19.
- **Source:** [Day 42: Learn Volume Based Liquidity Simply ✅](https://www.youtube.com/watch?v=TvWTYw5nONI) [00:44]-[01:00]

## Impulsive Move (1)
### Type 1 structure: impulse - correction - 50/61.8 retracement candle entry
- **Style / TF:** intraday · 
- **Indicators / concepts:** Fibonacci 50%, Fibonacci 61.8%, impulsive move, corrective move, flag and pole, retracement entry, change of character (CHoCH), double top (mentioned in captions)
- **Setup:** A clear impulsive leg (up for longs, down for shorts) followed by a corrective pullback. Do not enter at the top/bottom of the impulse ('top pe buy nahi karna hai').
- **Entry:** Long: when the correction reaches the 50%-61.8% retracement of the impulse and a green candle forms there, enter long (marked as the best trade). Short mirror: price retraces up into a 50-60% zone (two horizontal lines drawn) and a red candle forms in the zone; enter short there. A CHoCH (break below the low of the pullback leg) is also labelled near the entry area.
- **Stop loss:** Not explicitly written; on the short diagram the stop appears to be above the retracement zone / red candle (marked near the upper zone line). Long stop not shown.
- **Target:** Long: continuation of the impulse beyond the previous high. Short: large target far below the entry (circled X); written risk-reward label appears to read 'R 1:4' ('ratio game hai', 'bada target').
- **Filters:** Alternative entry on break of previous high = 'second best'; entering long well after the breakout near the end of the move = worst ('sabse bekaar').
- **Testable:** True — Detect swing pivots; impulse = swing low->swing high (long). On pullback, compute fib = high - (high-low)*[0.5,0.618]; if bar low touches [0.5,0.618] zone and close > open (green), buy at close; SL below 0.618 level or pullback low (assumption); TP = entry + 4*risk. Mirror for shorts with red candle in 50-61.8 zone of down impulse. Optional variant: buy on close above prior swing high (second-best entry).
- **Claimed:** None
- **Source:** [Day 94: Type 1 Market Structure Explained](https://www.youtube.com/watch?v=tw0ChZ5DoDs) [00:09]-[01:04]

## Three Outside Up (1)
### Three Outside Up bullish pattern
- **Style / TF:** swing · 
- **Indicators / concepts:** Three Outside Up, candlestick pattern, bullish engulfing, bullish
- **Setup:** Not shown. No prior-trend condition appears on screen or in the caption.
- **Entry:** Not shown. Pattern as drawn: candle 1 red; candle 2 green with body extending below candle 1 close and above candle 1 open; candle 3 green, opening inside candle 2 body and closing above candle 2 close. Caption: closes of the last two candles are outside the previous candle = bullishness.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** None shown.
- **Testable:** True — c1 = close[2] < open[2]; c2 = close[1] > open[1] and open[1] <= close[2] and close[1] >= open[2]; c3 = close > open and close > close[1]; signal = c1 and c2 and c3 -> bullish (body-size thresholds not defined in video)
- **Claimed:** None
- **Source:** [Three Outside Up Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=TWjjBqtpXRg) [00:02]-[00:13]

## Range Box (1)
### 15m consolidation-box breakout/breakdown watch (stock selection)
- **Style / TF:** intraday · 15m, 1d
- **Indicators / concepts:** EMA 200, EMA 50, Bollinger Bands 20, Fibonacci pivots weekly, range box, consolidation, support/resistance lines, gap down
- **Setup:** Stock forms a tight sideways range on 15m (SBIN: box 443.40-448.50 after a gap-down on 13 Jun 2022; M&M: box with a lower boundary ~1,014-1,018 after a dip to ~1,000). Lines are drawn at box top and bottom.
- **Entry:** Not shown on screen (implied: trade a move out of the box, direction not stated).
- **Stop loss:** Not shown.
- **Target:** Not shown; other red horizontal levels on the chart may serve as targets (SBIN ~433.5 below; M&M ~1,040 above, ~1,001 below).
- **Filters:** Stocks taken from a 'Green list' watchlist (M&M, SBIN, Reliance, NIFTY, BANKNIFTY).
- **Testable:** False — Range breakout could be coded (box = high/low of last N 15m bars when (max-min)/close < x%; long on close above box high, short on close below box low), but the video does not state N, x, direction or exits.
- **Claimed:** None
- **Source:** [Intraday Trading || Nifty Analysis || Stock Selection || Anish Singh Thakur || Booming Bulls](https://www.youtube.com/watch?v=TZf3HOM5Xe8) [03:07]-[04:40]

## Stop Loss Hunting (1)
### Stop-loss hunt below range support, then reclaim (visual only)
- **Style / TF:** intraday · 
- **Indicators / concepts:** stop loss hunting, false breakdown, support reclaim, long lower wick candle
- **Setup:** Price trades in a range between a horizontal high and a horizontal low; sells off down to the range low.
- **Entry:** Not stated. Visual: price breaks below the range-low line for several candles, a candle marked with an arrow forms the low, then strong green candles close back above the broken range low.
- **Stop loss:** Not stated (visual implies the swept low below support).
- **Target:** Not stated.
- **Filters:** None shown.
- **Testable:** True — range_low = min(low, N bars) before breakdown; breakdown = close < range_low; signal = within K bars after breakdown, close crosses back above range_low; stop = lowest low since breakdown. Parameters N, K are not given in the video.
- **Claimed:** None
- **Source:** [Candlestick Patterns for Beginners📈 #trading](https://www.youtube.com/watch?v=u-hGa87NL8E) [00:15-00:38]

## Sharp Sell-Off Followed By Sideways Base (1)
### Base breakout long back to the origin of the drop (as drawn on the chart)
- **Style / TF:** scalping · 1m, 1h, 1d
- **Indicators / concepts:** sharp sell-off followed by sideways base, range/base breakout, retest zone above the base, target at origin of the drop (prior high), multi-timeframe review (daily -> hourly -> 1m), daily consolidation range high and low
- **Setup:** Visual only: after a steep fall from a horizontal level, price ranges sideways for roughly 45 minutes (about 19:00-19:45 on the time axis); a white rectangle marks the top of that base. On the daily chart price is pushing out of the top of a multi-day consolidation that formed after a very large red candle.
- **Entry:** Visual only: long-position tool starts as price breaks above the white rectangle at the top of the base (about 19:45); a second white rectangle just above the base marks a small zone near the entry. Exact trigger is not stated on screen.
- **Stop loss:** Visual only: red stop zone of the position tool sits just below the top of the base / under the breakout candle - a small stop relative to the target.
- **Target:** Visual only: green target zone extends up to the red horizontal line at the level where the earlier drop started; price reaches that line. The drawn reward is several times the drawn risk (exact RR not readable).
- **Filters:** Trade taken in the evening session shown as 18:30-20:00 on the chart time axis, Mon 23 Feb '26 (chart timezone not readable). Higher-timeframe context checked on daily and hourly charts.
- **Testable:** False — Not testable as shown: the entry, stop and target are only visible as drawings and the spoken rules are missing. A rough OHLCV approximation would be: detect an impulsive drop from a swing high H, then a tight range for N bars; go long on a close above the range high, stop below the range high / breakout bar low, target H. Parameters (drop size, base length, range tightness) are not given in the video.
- **Claimed:** Title claims '$18,000+ Booked Live on YouTube'; no win rate stated on screen.
- **Source:** [$18,000+ Booked Live on YouTube🔥](https://www.youtube.com/watch?v=ufSQs7bDF2M) [00:00]-[00:15]

## Range Resistance (1)
### Range-top short with trailed stop (gold)
- **Style / TF:** intraday · 
- **Indicators / concepts:** range resistance, supply zone, trailing stop
- **Setup:** Gold trading sideways between a range high (red box ~4,044-4,050) and a range low (white line ~4,028), as drawn on screen.
- **Entry:** Short taken when price spiked into the red box at the range top and reversed (visual only; exact trigger not stated).
- **Stop loss:** Initial stop at the top of the red box; later trailed to the blue 'Trail' line (~4,040.5).
- **Target:** Green target zone extending well below the range low (TP not reached).
- **Filters:** None
- **Testable:** False — Visual only. Approximation: define range high/low over N bars; short when high pierces range high and close back inside; SL above the spike high; trail SL to entry-side level after a move; TP below range low. Rules not stated, so untested.
- **Claimed:** Caption: had the TP hit, the profit would have crossed 2 crore; it did not.
- **Source:** [Live #trading #gold](https://www.youtube.com/watch?v=uxxopGBZo2s) [00:14]-[00:27]

## Price Projection (1)
### Hand-drawn daily path projection after reversal from lows
- **Style / TF:** swing · 1d
- **Indicators / concepts:** price projection, support/resistance level, pullback then continuation
- **Setup:** After a down-leg and small-bodied candles near the low (around 13-14 Jul 2022), two strong up candles on the daily chart.
- **Entry:** Not stated on screen.
- **Stop loss:** Not stated on screen.
- **Target:** Drawn path points to a dashed horizontal level above the latest high (exact value not legible).
- **Filters:** None visible.
- **Testable:** False — Not testable: projection is a freehand drawing with no stated rules or numeric levels.
- **Claimed:** Implied by title 'Power of Technical Analysis' that the drawn projection played out the next week (visual only).
- **Source:** [Power of Technical Analysis || Booming Bulls #shorts](https://www.youtube.com/watch?v=v3LNnjWNioA) [00:00]-[00:24]

## Support Zone Breakdown (1)
### Short after breakdown of a marked zone (shown, not explained)
- **Style / TF:** intraday · 
- **Indicators / concepts:** Volume, support zone breakdown, volume spike, risk-reward ratio
- **Setup:** Price below a white resistance line and breaks down through an orange horizontal zone with a large volume spike.
- **Entry:** Short placed during the fall after the breakdown (caption 'Girte Hue Aur ... Pe Sell Kiye'); exact trigger not shown.
- **Stop loss:** Stop 11.3 (0.327%) above entry (position tool, amount 750).
- **Target:** Target 11.3 (0.327%), RR 1 on the late entry; main short earlier had stop 5.694 (0.165%), target 35.279 (1.025%), RR 6.2.
- **Filters:** None stated.
- **Testable:** False — Not testable as shown: zone definition and entry trigger are not given on screen.
- **Claimed:** Overlays '$140,000+ BOOKED', 'Book $117,000'; popup profit +117,242 USD; P/L +103,038 and +102,218 shown.
- **Source:** [Check the related video below for the full video](https://www.youtube.com/watch?v=v6QUDiMh-FA) [00:18.5]-[00:36.5]

## Resting Limit-Order Liquidity (1)
### Short into large heatmap sell liquidity after hunt/engulf
- **Style / TF:** intraday · 1m, 5m
- **Indicators / concepts:** order book heatmap, order-flow footprint / volume profile, resting limit-order liquidity, liquidity hunt, engulfing rejection, round number 4200
- **Setup:** Heatmap shows a strong, persistent sell-side liquidity band (red/yellow line) near $4,200 above price; price trending up toward it.
- **Entry:** When price reaches the band and hunts it (spikes into/through) then the order gets absorbed and an engulfing rejection forms, sell (captions 'usko hit', 'sell tabhi', 'engulf hogi', 'hunt huyi hai', 'laga do').
- **Stop loss:** Short stop shown above entry around 4,174 then trailed to about 4,170.7 as price fell (visible on position row); exact rule not stated.
- **Target:** Held while price dropped roughly 4,172 -> 4,155; positions closed manually with 'Close all XAU/USD positions'. No fixed RR stated.
- **Filters:** Only evident condition is presence of strong heatmap liquidity at a round number.
- **Testable:** False — Requires order-book/heatmap depth data, not available from OHLCV. OHLCV proxy only: short after a bar wicks above a round number (e.g. 4200) and closes back below with bearish engulfing.
- **Claimed:** $125,000+ booked live on YouTube on 29 Sep 2026
- **Source:** [Booked $125,000 Live On YouTube ✅ #trading](https://www.youtube.com/watch?v=VAHjqDuki6s) [00:06]-[01:09]

## Three White Soldiers (1)
### Three White Soldiers bullish reversal
- **Style / TF:** swing · 
- **Indicators / concepts:** Three White Soldiers, candlestick pattern, bullish reversal, prior downtrend
- **Setup:** A downtrend must precede the pattern (on-screen text: 'if formed after a downtrend').
- **Entry:** Not shown. Pattern drawn as three consecutive green candles, each opening inside the upper part of the previous body and closing above the previous close (stair-step higher), with up-arrows beside each body.
- **Stop loss:** Not shown.
- **Target:** Not shown; only described as indicating a bullish reversal.
- **Filters:** Prior downtrend required; downtrend definition not shown.
- **Testable:** True — downtrend = close[-4] < close[-4 - N] (N undefined in video); c1,c2,c3 = last 3 bars; all(close > open); c2.close > c1.close and c3.close > c2.close; c1.open < c2.open < c1.close; c2.open < c3.open < c2.close; signal = bullish reversal (entry/exit rules must be assumed)
- **Claimed:** None
- **Source:** [Three White Soldiers Candlestick Pattern || Booming Bulls #shorts](https://www.youtube.com/watch?v=VMQRZauWiWA) [00:05]-[00:13]

## Consolidation After Spike (1)
### Dow Jones short after spike consolidation (signal example)
- **Style / TF:** intraday · 
- **Indicators / concepts:** consolidation after spike, confirmation entry, breakeven stop
- **Setup:** Chart shows a large bullish spike candle followed by a small sideways consolidation (blue box).
- **Entry:** 'Sell Now' after 'Waiting for the confirmation'; the confirmation itself is not described on screen.
- **Stop loss:** Not shown; later post says to give space to the breakeven order above the 50240 level.
- **Target:** Not shown; 'Final Target Smashed' after a drop well below the consolidation.
- **Filters:** None shown.
- **Testable:** False — Not testable: the confirmation trigger, stop and target are not stated; only the chart picture of a short after post-spike consolidation is visible.
- **Claimed:** 'Dow Jones Final Target Smashed' and 'Gold Final Target Smashed' posts.
- **Source:** [#trading from around the world 🌎](https://www.youtube.com/watch?v=WAkcPXg_DeY) [00:22]-[00:37]

## Horizontal Level Breakout (1)
### Gold break above marked level at ~19:00 ('-VE RRR strategy' reference, visual only)
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** session indicator (New York 1300-2200, London 0700-1600, Tokyo 0000-0900, Sydney 2100-0600) on the referenced video chart, horizontal level breakout, small consolidation before breakout, session-time trade, risk larger than or similar to reward (-ve RRR, per video title), quick target then exit
- **Setup:** As shown: gold recovers from a dip and forms a few small candles (one green, one red, one green) right at a blue horizontal line around 18:45-19:00 on the chart axis; the presenter measures this small cluster with his fingers.
- **Entry:** Long on the green candle that closes above the blue line at about 19:00 chart time (position tool starts at that candle's close). App post sequence: 'Be Ready - We might get Long opportunity in Gold' (05:27 PM), 'Buy Now' (05:30 PM).
- **Stop loss:** Red box extends below the blue line to under the lows of the small consolidation candles; price value not readable.
- **Target:** Green box visually about 1 to 1.5 times the stop height; it is tagged by the wick of the fourth consecutive green candle (about 10-12 minutes later), after which price reverses hard. App post: '70++ Pips Captured' (05:43 PM); trade window shown as 2025.12.01 13:29:59 -> 13:42:22.
- **Filters:** Time-of-day: entry at 19:00 on the chart axis (app shows 13:29:59 start, apparently a different time zone). The referenced video chart is dated Wed 22 Oct '25 19:15 with session boxes drawn.
- **Testable:** False — Not fully codable from frames: how the blue level is chosen and the exact stop/target sizes are not visible, and the '-VE RRR' rules are in another video. Proxy to test: on XAUUSD 5m at 19:00 IST, if candle closes above the high of the prior 3-candle cluster -> buy at close; sl = cluster low; tp = 1.0-1.5 * risk; exit at tp/sl.
- **Claimed:** App post: 'If you've seen the -ve RRR Strategy, you already know how powerful it is. Last week out of 5 working days, it gave us 3 clean Target...' and '70++ Pips Captured' on this trade.
- **Source:** [Trading Skill Set!! #trading](https://www.youtube.com/watch?v=wFRofNAwXAo) [00:11]-[00:56]

## Pullback To Retracement Zone (1)
### Trendline-backed Fib 0.382-0.5 pullback long, confirm on close
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** Fibonacci retracement 0.382-0.5, rising trendline/channel, pullback to retracement zone, close-back-above confirmation, news/event candle
- **Setup:** 1h uptrend with rising trendline holding the lows. On 5m, price makes an impulse up from the trendline; mark the 0.382-0.5 retracement of that impulse as the 'Important area'.
- **Entry:** After price retraces into the important area, enter long when a candle closes back above the horizontal level just above the area ('bullish momentum on good closing').
- **Stop loss:** Below the important area (shown ~0.00107, 0.09%).
- **Target:** Position box target dragged from RR 0.76 to 1.48 to 2.41 (0.00254, 0.22%); actual TP 1.14595 vs entry 1.14367, SL 1.14252 (about 2:1).
- **Filters:** Trend context from 1h trendline; trade coincided with a large event candle at ~18:00 chart time (event not named on screen).
- **Testable:** True — 1h: require higher lows above linear-regression/trendline. 5m: swing_low->swing_high impulse; zone = [hi-0.5*(hi-lo), hi-0.382*(hi-lo)]; after a bar trades into zone, long when close > recent consolidation level (e.g., highest close of last k bars); SL = zone_low - buffer; TP = 2R.
- **Claimed:** Single trade: EURUSD buy 26.36 lots, +0.00228 (0.20%), profit 6,010.08; title claims $6000+.
- **Source:** [EVENT CANDLE💰 $6000+ Profit in EUR/USD #forextrading](https://www.youtube.com/watch?v=wpXFQlig3-M) [00:17]-[01:18]

## Point Of Control (1)
### Previous-day volume profile POC consolidation breakout
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** Fixed Range Volume Profile (POC), session breaks, point of control, consolidation box, breakout, previous session volume profile
- **Setup:** Enable session breaks. Draw Fixed Range Volume Profile over the previous day's session (Monday) and extend its POC line into the next day. Next day (Tuesday) price consolidates in a tight box at/around the POC level.
- **Entry:** Enter long when a candle breaks out above the top of the consolidation box ('BREAKOUT' arrow at the breakout candle).
- **Stop loss:** Below the bottom of the consolidation box (red stop zone).
- **Target:** Target box above entry; risk-reward shown on the tool grows from 1 to about 1.5, 2.45 and 2.52 as the target is dragged up to the swing high reached. Fixed target rule not stated.
- **Filters:** Uses previous session's POC as reference; only the example of a bullish breakout is shown.
- **Testable:** True — On 15m bars: compute prior day's volume-at-price (bucket close or typical price weighted by volume) and take the max bucket as POC. Next day: detect a range of N bars whose high-low is small and which contains POC; long when close > range_high; SL = range_low; TP = entry + 2R (R target not stated, test 1-2.5). Forex volume is tick volume; N and range tightness are assumptions.
- **Claimed:** On-screen text '70%+ win rate' for the 'Magic Indicator'.
- **Source:** [Did you know about this Magic Indicator? #trading](https://www.youtube.com/watch?v=WsWla3eWV6U) [00:09-00:58]

## Break Of Structure (1)
### 15m BOS + 200 MA pullback, 5m liquidity sweep then buy on new high
- **Style / TF:** intraday · 15m, 5m
- **Indicators / concepts:** MA 200, break of structure, order block, liquidity sweep, pullback
- **Setup:** On 15m, after a break of structure, price pulls back and takes support at the 200 moving average; mark an order block.
- **Entry:** On 5m: price makes a breakdown that sweeps liquidity; when it then makes a high (breaks back up), buy.
- **Stop loss:** At/below the zone (price nearly hit it before reversing).
- **Target:** Target not quantified; was hit.
- **Filters:** None stated.
- **Testable:** True — 15m: bullish BOS then close near SMA200 (touch). 5m: low < prior swing low (sweep) then close > recent swing high => long; SL below sweep low / zone; TP fixed R.
- **Claimed:** Target hit; shared in free Telegram.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28) [03:02]-[04:03]

## Gap Zone (1)
### NIFTY gap-zone rejection short
- **Style / TF:** intraday · 3m, 1m, 5m
- **Indicators / concepts:** gap zone, previous day low, rejection candle, breakdown and retest, trend line
- **Setup:** Mark gaps; gaps act as strong zones. Example: previous day low and current day high formed an important zone.
- **Entry:** When price comes into the gap zone and forms a rejection candle (proper red candle), short. On another day, short on breakdown and retest of the same zone (first candle sell would also have worked).
- **Stop loss:** Not stated; moved to breakeven after target 1.
- **Target:** Target 1 then target 2; he exited at breakeven after T1 both days and target 2 was subsequently hit. Another example used handle of a U-shape/cup-and-handle as target, booked 47 points.
- **Filters:** After a gap-down big red candle, do not enter in the first minute; wait for a base.
- **Testable:** True — Define gap zone = [prev day low, today's open] for gap-down (or prev close vs open). Short when price retraces into zone and closes bearish below open of rejection; SL above zone high; TP1/TP2 at fixed R; compare BE-after-T1 vs hold.
- **Claimed:** He says holding instead of breakeven would have hit target 2 on both days.
- **Source:** [Gold & Bitcoin Analysis for This Week || Trade Logic Series](https://www.youtube.com/watch?v=wxirWNzVr28) [05:04]-[07:06]

## Atr Volatility Check (1)
### Range sweep then bullish FVG long (gold 5m)
- **Style / TF:** intraday · 1h, 5m
- **Indicators / concepts:** ATR 24 (RMA), ATR volatility check, session range box, range low break / sweep, fair value gap, risk-reward
- **Setup:** Visible only: ATR(24, RMA) applied on 1h and 5m Gold; a box drawn over the 5m range from 04:00 to ~10:00 (chart time); price trades below the box low after 10:00 and then rallies with a strong bullish candle back into/above the range. The ATR threshold value and the bias rule are not readable or not stated on screen.
- **Entry:** Long from a small FVG zone marked on the strong bullish 5m impulse candle (~12:45-13:40 chart time), zone extended to the right; entry when price returns to the zone.
- **Stop loss:** Just below the FVG zone. Position tool first shows stop 8.503 (0.25%) with R:R 1, then is tightened to 4.222 (0.13%).
- **Target:** Fixed reward of about 2R (R:R label 2.01, target 8.503) in one view; another view sets target at a purple horizontal level (3,384.122) with R:R 2.63-2.69.
- **Filters:** ATR used as a filter (Step 1) but the exact condition is not visible; instrument Gold, chart session around 04:00-14:00 chart time.
- **Testable:** True — On 5m: range_hi/lo = max(high)/min(low) of bars 04:00-10:00; require low < range_lo after 10:00; detect bullish FVG where low[i] > high[i-2] after the sweep; buy limit at FVG top (or mid), stop = FVG bottom - small buffer, target = entry + 2*(entry-stop). ATR(24, RMA) filter threshold unknown - leave as parameter.
- **Claimed:** Single example shown hitting target (R:R 2.01-2.69); no win-rate claim.
- **Source:** [Day 27: ATR, Bias, FVG And Risk: Full Setup Explained](https://www.youtube.com/watch?v=xWl9BZ1_uHc) [00:12-01:24]

## Asian Session Range (1)
### Asian session range liquidity sweep reversal (gold)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Asian session range, liquidity sweep, London session, fixed RR 1:3
- **Setup:** Mark the high and low of the Asian session range (on-screen text: 'ASIA SESSION TIME: 5:30 IST TO 12:30 IST'; some labels read 6:30 IST). After the session ends (vertical line at ~12:25-12:30 IST) wait for the London session to break either the Asia high or Asia low.
- **Entry:** When price sweeps above the Asia high, trade short; when price sweeps below the Asia low, trade long (box placement: red SL box beyond the swept level, teal target box back toward the range). Exact entry trigger not shown; one day is labelled 'NO CANDLE CLOSING NO SETUP FORM NO TRADE', implying a candle close condition after the sweep that is not spelled out.
- **Stop loss:** Fixed 20 pips ('SL-20 PIPS ... FIX ALWAYS').
- **Target:** Fixed 60 pips ('TARGET-60PIPS FIX ALWAYS'), i.e. 1:3 risk-reward.
- **Filters:** Only after the Asian session (12:30 IST); only one trade per sweep; days where no sweep/close setup forms are skipped ('NO SETUP FORM NO TRADE TODAY').
- **Testable:** True — On XAUUSD 5m: asia_high/low = max(high)/min(low) between 05:30 and 12:30 IST. After 12:30: if high > asia_high and a candle closes back below asia_high -> short at close, SL = entry + 20 pips, TP = entry - 60 pips; mirror for asia_low -> long. One trade per day. Close-back-inside confirmation and pip size for gold (0.1 vs 0.01) are assumptions to verify.
- **Claimed:** Viewer's comment claims 60%+ win rate with 1:3 RR over a 2-month backtest. Visible samples (Jul-Aug 2025) show a mix of SL HIT and 1:3 target hit days.
- **Source:** [Deep Backtesting Truth #trading](https://www.youtube.com/watch?v=y59MhDIq1xk) [00:22-01:27]

## Fixed-Dollar Risk (1)
### Risk-based position sizing for a $1,000 gold target (1:2 RR)
- **Style / TF:** intraday · unknown (lower intraday)
- **Indicators / concepts:** fixed-dollar risk, position sizing from stop distance, 1:2 risk-reward, margin with leverage
- **Setup:** Gold (XAUUSD) sell at ~4,153 after a sharp drop and small bounce near a purple zone (setup not explained on screen).
- **Entry:** Market sell at ~4,153.
- **Stop loss:** Stop placed above entry (~4,158.6, about 5.5 points); risk fixed at $500 (0.53% of account shown).
- **Target:** Take profit dragged to ~4,143 for ~+$1,033 (about 2x the stop distance) to reach the $1,000 goal.
- **Filters:** None stated.
- **Testable:** False — Sizing rule is codeable: lots = risk_usd / (stop_distance_points * value_per_point_per_lot); TP = entry - 2 * stop_distance for shorts. Entry signal itself is not given, so no standalone strategy.
- **Claimed:** None
- **Source:** [How Much Capital Do You Need For $1,000 Profit? 📊 #trading #gold #forex #crypto #stockmarket](https://www.youtube.com/watch?v=Yc4JW6miWYo) [00:05]-[00:30]

## Inverted Head And Shoulders (1)
### Dow Jones 5m inverted head-and-shoulders breakout at important zone
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** inverted head and shoulders, breakout, zone
- **Setup:** Price at an important zone on 5m forms an inverted head and shoulders.
- **Entry:** Buy on breakout of the pattern (neckline).
- **Stop loss:** Not specified.
- **Target:** Not specified.
- **Filters:** Speaker says this is the only Dow Jones strategy he still trades.
- **Testable:** True — Detect 3 swing lows with middle lowest and shoulders within tolerance, neckline = max of intervening highs; buy on close above neckline; SL below right shoulder; TP = pattern height or 2R.
- **Claimed:** Speaker claims a good win rate, used for 2-3 years (no numbers).
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA&t=242s) [04:02]

## Golden Zone (1)
### NIFTY Fibonacci golden-zone retest
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** Fibonacci, golden zone, retest, three-touch level, gap open
- **Setup:** With frequent gaps, mark levels with three touches, see where market opens and whether it retests. Speaker observes Fib golden zones have been working well on NIFTY recently.
- **Entry:** When price returns to the golden zone, plan the trade in the prevailing direction.
- **Stop loss:** Not specified (price came near SL).
- **Target:** 60 NIFTY points.
- **Filters:** None stated; increased capital (~10 lakh) this time.
- **Testable:** True — Last impulse leg; golden zone = 0.5-0.618 retracement; enter on reaction candle in impulse direction; TP 60 pts.
- **Claimed:** Small profit after near-stop drawdown.
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA) [04:02]-[05:04]

## Opening Bodies Zone (1)
### NIFTY opening-bodies zone + round-number close
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** opening bodies zone, round number, retest vs close
- **Setup:** Zone drawn by connecting opening candle bodies; also a round number. Price drops to it; what matters is whether it retests or closes above.
- **Entry:** After a close above the zone/round number, enter long (direction implied).
- **Stop loss:** Not specified; stopped out.
- **Target:** 68 points.
- **Filters:** None.
- **Testable:** True — Zone = range of opening bars' bodies (multi-day); long on 5m close back above zone near round number; TP 68 pts.
- **Claimed:** Loss of ~56,000 using ~8 lakh capital.
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA&t=304s) [05:04]

## Descending Trend Line (1)
### Trend line + FVG tap short (gold, 15m)
- **Style / TF:** intraday · 15m
- **Indicators / concepts:** descending trend line, fair value gap, downtrend
- **Setup:** Descending trend line and a bearish FVG overhead in a downtrend.
- **Entry:** Sell when price taps the FVG and turns down.
- **Stop loss:** Moved to breakeven; got taken out (~1,200 loss reported).
- **Target:** 160 pips ($16).
- **Filters:** 15m strategy - slow to play out.
- **Testable:** True — Bearish FVG under a falling trendline; short on rejection close; TP = entry - $16; BE after partial progress.
- **Claimed:** Small loss / breakeven.
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA) [05:04]-[06:06]

## Range Between Two Levels (1)
### Range breakdown short (NASDAQ)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** range between two levels, breakdown, retest
- **Setup:** NASDAQ retested a level and was stuck between two levels.
- **Entry:** Sell after it breaks below the lower level.
- **Stop loss:** Not specified.
- **Target:** 215 points, set as system TP.
- **Filters:** None.
- **Testable:** True — Define range from two marked levels; short on close below lower; TP = entry - 215 pts.
- **Claimed:** ~$7,000 (systematic size).
- **Source:** [Gold Next Levels Explained || Trade Logic Series](https://www.youtube.com/watch?v=YEmDA434atA&t=427s) [07:07]

## Wick Rejection (1)
### 1-hour candle trend-change filter for gold
- **Style / TF:** intraday · 1h
- **Indicators / concepts:** wick rejection, trend change
- **Setup:** Gold in sell trend after consolidation breakdown.
- **Entry:** Keep only sell plans until a 1h candle shows a lower wick/pin with bullish body on top; only then form a buy view.
- **Stop loss:** Not applicable (bias filter).
- **Target:** Not applicable.
- **Filters:** Also: break above Friday's high 4051 changes plan.
- **Testable:** True — bias = 'sell' until a 1h candle with lower_wick > k*body and close > open appears (k not specified).
- **Claimed:** None
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=ZCioXqVCP9c&t=61s) [01:01]

## Previous Day Close (1)
### NIFTY previous-day-close / EMA / round-number trap sell (failed)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** EMA (unspecified), previous day close, trap, round number, liquidity
- **Setup:** Bearish market; price goes above previous day close (PDC) for liquidity, also trapping EMA, a level and the 23,700 round number.
- **Entry:** Sell after the trap above PDC.
- **Stop loss:** Hit by one candle; he says stops may need to be bigger, which he dislikes.
- **Target:** Not stated.
- **Filters:** Bearish context.
- **Testable:** True — Bearish trend; high > PDC (and > round number) then close back below PDC => short; SL above trap high; record result.
- **Claimed:** Loss ~43,000.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=ZCioXqVCP9c) [04:04]-[05:05]

## Trend Line (1)
### Trend-line break retest sell (Nasdaq, failed)
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** trend line, higher high higher low, retest
- **Setup:** Choppy uptrend repeatedly supported by a trend line (HH/HL); then a close below it.
- **Entry:** Sell on retest after close below trend line; also tried after a new low.
- **Stop loss:** Hit on both.
- **Target:** Not stated.
- **Filters:** None.
- **Testable:** False — Trend line drawn visually.
- **Claimed:** Stop loss hit.
- **Source:** [Gold Price Prediction This Week || Trade Logic Series](https://www.youtube.com/watch?v=ZCioXqVCP9c) [06:06]-[07:08]

## Market Structure Type 3 (1)
### Avoid Type 3 market structure (no-trade filter)
- **Style / TF:** intraday · 
- **Indicators / concepts:** market structure type 3, impulsive move, no-trade zone, avoid guessing
- **Setup:** Market makes an impulsive breakout move (steep move with only tiny pullbacks), then falls back in a choppy way.
- **Entry:** None; the instruction is to avoid trading this structure. Captions ask 'pullback milta hai ... ya sell karoge?' implying no clear side.
- **Stop loss:** Not applicable.
- **Target:** Not applicable.
- **Filters:** Used as a filter: skip trades when the structure is Type 3.
- **Testable:** False — Not defined precisely on screen. Would need an impulsive-move definition (e.g. N consecutive bars with shallow pullbacks) and a choppy-reversal definition; thresholds not given.
- **Claimed:** Captions: buying here gives 'mostly loss'.
- **Source:** [Day 96: Type 3 Market Structure Explained](https://www.youtube.com/watch?v=zJ1PnnhMOLM) [00:08]-[00:47]

## Support/Demand Zone (1)
### Zone-touch confirmation long with breakeven after Target 1 (NIFTY options)
- **Style / TF:** intraday · 5m, 1d
- **Indicators / concepts:** support/demand zone, confirmation candle, breakeven stop after first target, partial targets
- **Setup:** Bullish plan announced early in the session ('Planning Long entry in NIFTY' ~10:23 AM). On 5m, price falls into a purple horizontal zone drawn below the morning range.
- **Entry:** Wait for confirmation ('Waiting for the confirmation', ~11:02 AM); buy when a green reversal candle forms from the zone ('Buy Now' ~11:15 AM), executed via NIFTY 24800 CE.
- **Stop loss:** Position-tool stop placed just below the purple zone / reversal low (exact value not readable).
- **Target:** Target 1, then move SL to breakeven to make the trade risk-free; Target 2 then book profits. Option exit at 197.52 vs entry 140.11.
- **Filters:** Daily chart shows NIFTY having rallied back to a prior horizontal zone; no other filter visible.
- **Testable:** False — Zone is hand-drawn; approximate: zone = prior swing-low band on 5m; long when a bar low enters zone and bar closes green above prior bar high; SL = zone low; T1 = 1R -> move SL to entry; T2 = 2R. Exact zone/RR not shown, so faithful backtest not possible.
- **Claimed:** Single trade: 24800 CE +Rs 2,08,955.50 (3640 qty, 140.11 -> 197.52); also RELIANCE Fut +Rs 3,78,850 and HDFCBANK Fut +Rs 4,09,747 shown.
- **Source:** [Nifty #trading](https://www.youtube.com/watch?v=zlkr0vJ9Ook) [01:02]-[01:35]

## Previous Day High/Low (1)
### Daily candle range: 1m reclaim after break of daily low
- **Style / TF:** intraday · 1d, 1m
- **Indicators / concepts:** previous day high/low, multi-timeframe, false breakdown, candle high break entry
- **Setup:** Mark the high and low of the daily candle (drawn red daily candle with lines extended). On 1m, price drops below the daily-candle low.
- **Entry:** After a green 1m candle forms below/at the daily low, entry is marked at its high ('Hig' ... 'Entry'). Exact confirmation not stated.
- **Stop loss:** 'SL' marked at the low made below the daily low.
- **Target:** Drawn line from entry up to the daily-candle high line (top horizontal). RR not written; live examples show RR 1 and about 2.05.
- **Filters:** '2 Stoploss' written and underlined; possibly a limit of two stop-losses (meaning not confirmed).
- **Testable:** True — prev_day_high/low from daily bars; on 1m: if low < prev_day_low and a bullish candle closes, buy stop at that candle's high; SL = lowest low since breach; TP = prev_day_high (or fixed RR). Optionally stop for the day after 2 losses. Rules inferred from drawing only.
- **Claimed:** Live chart position tools show 'Risk/reward ratio: 1' (target 4.04, 0.085%) and another at 2.05; no win-rate claim.
- **Source:** [Best Strategy To Make Money In Trading](https://www.youtube.com/watch?v=76N-b4D2NhQ&t=36s) [00:36]

## Liquidity Sweep Below Support (1)
### Support sweep before rally to prior high (stop-hunt illustration)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity sweep below support, stop hunt, prior high target
- **Setup:** After a rally, price pulls back to a horizontal support at the base of that rally; prior high above.
- **Entry:** Shown: long at the support line. The sketch implies price first sweeps below support to a lower wick low (circled) before reversing; no explicit post-sweep entry is drawn.
- **Stop loss:** Shown: 33.66 (0.044%) below support -> stopped; 120.20 (0.157%) below -> also shown closed at a loss.
- **Target:** 74.29 (0.097%) shown on the box; sketch path goes to the prior high (yellow line) and above.
- **Filters:** None visible.
- **Testable:** True — sup = base of last impulse; prior_high = impulse high. If low < sup and close back > sup (sweep), go long; stop below sweep low; target prior_high. Post-sweep entry is inferred from the sketch, not stated.
- **Claimed:** Example longs at support shown losing: -33.66 (RR 2.21 plan) and -120.20 (RR 0.62 plan).
- **Source:** [Master Liquidity Concept📈🚀](https://www.youtube.com/watch?v=_-6BKhyJ-Mo&t=10s) [00:10]

## Rally Identification (1)
### Rally then first pullback candles entry (candle psychology)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** horizontal levels, rally identification, first pullback, red candle count (1st/2nd/3rd), trend continuation, demand zone
- **Setup:** Identify a clear rally (series of strong green candles) away from a key level.
- **Entry:** Long after the pullback red candle(s) once green candles resume, near the pullback low / demand box (drawn arrows point at the small red-candle cluster followed by a green candle). Exact trigger not stated on screen.
- **Stop loss:** Long-position tool stop shown below the pullback low (red box); no numeric rule.
- **Target:** Next horizontal level above (top green line); no RR stated.
- **Filters:** Whiteboard marks 1st/2nd/3rd red candles, suggesting earlier pullbacks in a rally are preferred; not explicit.
- **Testable:** True — Proxy (assumption from drawings): rally = N consecutive/majority green 1m candles with net gain > k*ATR; then 1-3 red candles; enter long when a green candle closes above the last red candle's high; stop below pullback low; target prior swing high or fixed R. Count of the pullback (1st vs 3rd) as a filter.
- **Claimed:** None
- **Source:** [How to Enter a Trend Using Candle Psychology](https://www.youtube.com/watch?v=BBQixPfzoeQ) [00:10]-[07:20]

## Previous Low Liquidity (1)
### Buy NIFTY call after index sweeps prior low and reclaims it
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** previous low liquidity, liquidity sweep, reversal, option strike chart
- **Setup:** Horizontal line drawn at a prior low on the NIFTY 1m chart (previous session low / earlier swing low). In the morning session price falls below this line.
- **Entry:** After the dip below the line, price turns back up above it; long (ATM call, e.g. 24500 CE) is taken near the low, timed on the option's own 1m chart at its low (around 09:43 on 10 Aug '26).
- **Stop loss:** Below the option's low marked on the option chart (Long Position tool shows Stop 5.40, 4.42%).
- **Target:** Not stated; Long Position tool shows Open P&L 13.36 and Risk/Reward Ratio 9.76 as price rallied.
- **Filters:** Morning session (09:15-10:00 examples); NIFTY weekly option near ATM strike.
- **Testable:** True — On NIFTY 1m: level = previous day low (or lowest swing low of prior session); if after 09:15 low < level and a later close > level within N bars -> long signal; stop = sweep low; target unspecified (test fixed R multiples). Option-chart stop placement needs option OHLCV, not index data.
- **Claimed:** Example option trade shown with R:R 9.76 (open P&L 13.36 on a 5.40 stop).
- **Source:** [NIFTY Option Secret Nobody Tells You 🤫📈](https://www.youtube.com/watch?v=dk-VvP4582k) [01:20]-[03:04]

## Pump / Vertical Impulse (1)
### PPT: retest of the pump-candle base after a vertical rally
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** volume, pump / vertical impulse, base of impulse candle, pullback retest, support
- **Setup:** Coin is flat, then makes a near-vertical rally with a very large green candle and volume spike (e.g. ~24% in 7 five-minute bars); price then chops sideways above the impulse.
- **Entry:** Horizontal line drawn at the bottom (start) of the large vertical green candle; when price later retraces to this line, the touch is circled and an up-arrow is drawn, implying a long / bounce at that level. Exact trigger not visible.
- **Stop loss:** Not shown (audio pending).
- **Target:** Not shown; arrow drawn upward from the retest only.
- **Filters:** Only shown on an explosive, high-volume pump in a small crypto pair.
- **Testable:** True — On 5m bars: detect impulse when a green candle range >= k*ATR(20) (or N-bar gain > ~20%) with volume >= m*avg volume; level = open (or low) of the impulse candle; after at least X bars, buy when low <= level*(1+tol) and close > level; SL/target must be chosen by tester (not given).
- **Claimed:** None
- **Source:** [PPT Strategy Explained 🤫](https://www.youtube.com/watch?v=EhjLJfAkRaQ) [00:15]-[01:51]

## Key Level (1)
### Buy at key horizontal support with re-entry (XAUUSD 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** horizontal support/resistance, key level, support reaction, re-entry, point of view (bias), retail vs operator
- **Setup:** A key horizontal support level is identified (yellow line, about 4,840 on XAUUSD); text on chart says if there is no war-related big news this level should hold.
- **Entry:** Long-position tool placed after price reacts from a shorter-term support/higher low; a second 'REENTRY' long drawn after a pullback. Exact trigger not stated on screen.
- **Stop loss:** Stop placed just below the local support line (one example stop about 4.9 points, another about 3.8 points).
- **Target:** Targets above, risk-reward shown about 2.87 on one trade and 1 on another.
- **Filters:** No major war-related news (on-screen note).
- **Testable:** False — Key level is discretionary and the trigger is not stated; a rough proxy would be long on 1m when price touches a prior swing-low support and closes back above, stop below the low, target 2-3R, but this is not stated as a rule.
- **Claimed:** None
- **Source:** [POV & Chart Reading | Learn How to Read Charts Like a Pro 🎯 #trading](https://www.youtube.com/watch?v=fJTElCywQ78) [02:29]-[10:49]

## Exponential Moving Average (1)
### 9 EMA on 1-minute chart with shorts at horizontal resistance
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** EMA 9, exponential moving average, resistance, short position tool
- **Setup:** EMA 9 (close) plotted on a 1m chart; yellow horizontal lines drawn at prior highs (resistance) and a white line at a recent swing-low area.
- **Entry:** Not stated on screen. Short Position tool is placed with price near the yellow resistance line (BTCUSDT about 91,0xx; XAUUSD about 4,162).
- **Stop loss:** Red box above the resistance line (XAUUSD tool top about 4,163).
- **Target:** Green box below (XAUUSD to about 4,156.7); rule for the level not shown.
- **Filters:** None visible.
- **Testable:** False — Not codeable: the relationship between EMA 9 and the entry trigger is not visible; only EMA 9 on 1m plus manual resistance lines and risk-tool boxes are shown.
- **Claimed:** None
- **Source:** [EMA-Based Strategy Fully Explained](https://www.youtube.com/watch?v=ival0cWJFhA) [03:20]-[03:46]

## Hidden Liquidity (1)
### Range low sweep toward deeper 'hidden' level (visual only)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** hidden liquidity, range high/low, liquidity sweep, breakout retest, destination level
- **Setup:** Range formed after an up-move, with an older lower level beneath the range (drawn in sketch).
- **Entry:** Not stated. Sketch shows reversal up either from just below the range low or from the deeper lower level; chart shows a 'PRO BUYER' label at a breakout-and-retest of a mid level.
- **Stop loss:** Not stated; a long-position tool with a red stop box is visible on the chart but values are unreadable.
- **Target:** 'destination' label at the top horizontal level on the chart; sketch target is new highs above the range.
- **Filters:** XAUUSD 1-minute, evening session (approx 20:00-22:30 chart time) on 06 Jul '26.
- **Testable:** False — No written rule; could later be modelled as: range = recent swing high/low; if price breaks range low, expect move to next older swing low before reversal. Needs audio to define.
- **Claimed:** None
- **Source:** [Hidden Liquidity Concept 🤫](https://www.youtube.com/watch?v=kDQ2ISyH3JQ) [00:01]-[01:10]

## Liquidity At Swing Low (1)
### Short from upper level toward swing-low liquidity (shown as a failed trade)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** liquidity at swing low, operator target, risk/reward box
- **Setup:** Price at an upper horizontal level that had capped price before; a lower horizontal level marks a prior swing low ('my enemy liquidity').
- **Entry:** Short at the upper horizontal level (position tool placed there).
- **Stop loss:** Just above the upper level: 3.72 points (0.081%).
- **Target:** First shown 43.64 points (0.951%) well below the liquidity line (RR about 11.7); later frame shows target 19.41 points (0.423%) (RR 5.27).
- **Filters:** None visible.
- **Testable:** True — upper = recent swing high/resistance; liq = prior swing low; short when price returns to upper; stop = upper*1.0008; target = beyond liq. Outcome shown: low touched liq and reversed back to entry. Lesson behind the failure is not visible without audio.
- **Claimed:** Labelled by presenter as a failed trade ('operator target not done'). Position tool showed Open P&L 5.96 at one point, RR 11.73 / 10.92 / 5.27 (planning numbers).
- **Source:** [Benefits Of Liquidity Trading 📊](https://www.youtube.com/watch?v=KEbzTZyEGyM&t=9s) [00:09]

## Major Resistance (1)
### Breakout after repeated tests of major resistance
- **Style / TF:** swing · 
- **Indicators / concepts:** major resistance, multiple tests, buyers vs sellers, breakout
- **Setup:** Uptrend runs into a major resistance; price is rejected and comes back to the level several times (whiteboard shows 3 touches with a deeper pullback before the last one).
- **Entry:** Not shown; final drawing labels the move through resistance as 'Breakout'.
- **Stop loss:** Not shown.
- **Target:** Not shown; arrow points upward after the breakout.
- **Filters:** None visible.
- **Testable:** True — res = level with >=3 swing-high touches within tolerance; signal when close > res after the 3rd test. Entry/stop/target not stated; any test would need assumed exits.
- **Claimed:** None
- **Source:** [Secret Price Action 🤫](https://www.youtube.com/watch?v=KSLfZC97XfM&t=120s) [02:00]

## Hammer Candle (1)
### Hammer at horizontal level (shown, rule unstated)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** hammer candle, lower wick rejection, horizontal level, impulse candle base
- **Setup:** Visual only: horizontal yellow line drawn at the base/open of a large green impulse candle; price pulls back to that line.
- **Entry:** Not stated. A candle with a long lower wick touching the line is circled.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** None shown.
- **Testable:** False — Untestable as given: no trigger, stop or target, and the second example shows the hammer failing (price broke below the line), so the intended conclusion (buy the hammer vs. do not trust it) is unknown without audio. Candidate pattern: lower_wick = min(open,close)-low >= 2*abs(close-open) and low near level where level = open of a large bullish candle.
- **Claimed:** None
- **Source:** [Master The Hamer Candle 📊](https://www.youtube.com/watch?v=lkbT0KqH6Fo) [00:00]-[00:51]

## Trendline Trap (1)
### Avoid shorting trendline touch after strong impulse; buy the pullback low instead (visual)
- **Style / TF:** intraday · 
- **Indicators / concepts:** trendline, trendline trap, impulse move, pullback, breakout through trendline
- **Setup:** Rising trendline drawn across earlier swing highs; price rallies sharply (impulse) into the trendline and a horizontal level, then pauses in a small sideways pullback just below it.
- **Entry:** Long at the low of the small pullback/consolidation (lower white horizontal line), not a short at the trendline.
- **Stop loss:** Just below the pullback low (small red zone under the long box).
- **Target:** Well above the trendline (top of the teal box); exact RR of the long not shown, box is several times taller than the stop.
- **Filters:** None visible; timeframe and session not shown.
- **Testable:** True — Approximation: fit a line through the last 2 swing highs; if price rallies N bars strongly into that line, then forms a range of k bars below it, place buy limit at range low, stop = range low - buffer, target = fixed RR (e.g. 3-4R). Line fitting, impulse size and range length are not stated.
- **Claimed:** Caption claims '90% traders lose' with the trendline trade; no win rate for the alternative.
- **Source:** [Trending Trap 🪤](https://www.youtube.com/watch?v=PTGsDnTIqBQ) [00:00]-[01:27]

## Strong Trend (Super Bull / Super Bear) (1)
### Super bear trend: short pullback highs, scale out
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** strong trend (super bull / super bear), pullback entry, lower highs, partial profit booking
- **Setup:** A strong one-directional move ('Super Bull' / 'Super Bear' written on chart); example is a steady gold sell-off on 1m.
- **Entry:** Short at the high of a small pullback within the down-move (red box marked '-EN'; live example 'Entry' written at circled pullback highs). Exact trigger not visible.
- **Stop loss:** Short position tool stop just above the pullback high (about 1.8 points above entry in the live example: 3,974.58 vs 3,972.81); 'SL' label drawn at a later pullback. Rule not stated.
- **Target:** Annotations '20% Book' and circled '50% / 60%' with 'Exit' suggest partial booking (20%) and exiting a larger portion (50-60%), but the triggering levels are not visible.
- **Filters:** None visible.
- **Testable:** False — Rough version: if 1m trend strongly down (e.g. consecutive lower highs), short on a pullback high with stop above it; scale out 20% then 50-60%. Percent-booking levels and trend definition missing without audio.
- **Claimed:** None
- **Source:** [Ultimate Trading Strategy](https://www.youtube.com/watch?v=rk55TvMwOhU&t=18s) [00:18]

## Pullback In Uptrend (1)
### Pullback long toward 'destiny' level (visual only)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** pullback in uptrend, prior highs, destination/'destiny' target level
- **Setup:** Up-move with horizontal lines at earlier highs, followed by a pullback (as drawn on chart).
- **Entry:** Not stated; long-position box entry is near the pullback low (around 21:38-21:40 chart time).
- **Stop loss:** Box stop zone sits just below a yellow line at the pullback low; exact rule not stated.
- **Target:** Top horizontal line labelled 'destiny'; green zone is several times taller than the red zone (RR value not displayed).
- **Filters:** XAUUSD 1-minute, evening session on 17 Jun '26.
- **Testable:** False — No rule is shown; only a single annotated chart. Needs audio to define how the entry and 'destiny' level are chosen.
- **Claimed:** None
- **Source:** [Simple Strategy To Become Profitable In Trading 📈](https://www.youtube.com/watch?v=wJjTtEjz4GE) [00:00]-[01:13]

## Trend Entry (1)
### Sell the first pullback to the broken level in a fresh downtrend (avoid FOMO entries)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** horizontal level, trend entry, pullback, retest of broken level, FOMO late entry
- **Setup:** Price makes a strong impulsive drop and breaks below a horizontal level; trend is clearly down.
- **Entry:** Sell when price pulls back up to the broken horizontal level and rejects (circled area labelled 'Sell'); do not enter late at the end of an extended move (labelled 'FOMO').
- **Stop loss:** 'SL' is written next to the early entry box on the whiteboard, apparently above the pullback; exact rule not readable.
- **Target:** 'Exit' is written further down the trend; exact rule not shown.
- **Filters:** Only enter early in the trend, near the start of the move rather than after it is extended.
- **Testable:** False — Partially codable: after a breakdown of a recent swing-low/level, short on first retest of that level with rejection; but SL/exit rules and the 'scoop' / 'red candle' conditions are spoken and not readable, so not reliably codable from frames.
- **Claimed:** None
- **Source:** [How To Enter A Trend Like A Pro 🎯📈](https://www.youtube.com/watch?v=wtdyzRciCzw) [00:00]-[02:41]

## Liquidity Above Prior High (1)
### Long from range higher-low toward prior high (liquidity above)
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity above prior high, range high as target, higher-low support
- **Setup:** After a sharp sell-off and V-recovery, price consolidates above a higher-low level (middle blue line) and below the prior range high (top blue line).
- **Entry:** Long near current price inside the consolidation, just above the middle level (position tool placed there; no explicit trigger stated in audio).
- **Stop loss:** First shown below the lower swing-low line (stop 2.66%, RR 1.47); then moved to just below the middle higher-low line (stop 0.94%, RR 4.33-5.25).
- **Target:** Top blue line (prior high), about 3.9-4.9% away; final shown RR 5.25.
- **Filters:** Audio: choose between the long and the short by judging which trade will give the bigger momentum move (not quantified).
- **Testable:** True — level_top = prior swing high before sell-off; level_mid = most recent higher low after recovery; if close between level_mid and level_top: buy; stop = level_mid - small buffer; target = level_top. Entry trigger inferred from tool placement only; the 'more momentum' choice is discretionary.
- **Claimed:** Position tool shows RR 1.47 -> 2.6 -> 4.33 -> 5.25 as stop is tightened (planning numbers, not results).
- **Source:** [How Liquidity Work](https://www.youtube.com/watch?v=xrHo8EIXwyE&t=46s) [00:46]

## Liquidity Sweep Above High (1)
### Short at prior high after liquidity grab, target opposite swing low
- **Style / TF:** intraday · 
- **Indicators / concepts:** liquidity sweep above high, reversal from range high, target opposite liquidity, multiple targets
- **Setup:** Price expected to rally into the top blue line (prior high), take the liquidity above it, then reverse; sketched at [00:17]-[00:25] and [00:41].
- **Entry:** Short at the top blue line (prior high).
- **Stop loss:** Just above the top line: 0.000006 (0.45%).
- **Target:** Speaker asks where the first and second targets can be placed while dragging the box: 2.30% (RR 1-5.17), 3.56% (RR 8, near the middle line), 4.90% (RR 11), final 6.98% at the lower blue line (sell-off swing low), RR 15.67.
- **Filters:** Audio: take the side (buy-side or sell-side) expected to give the bigger momentum move.
- **Testable:** True — level_top = prior swing high; level_mid = higher low; level_low = swing low of the prior sell-off; when high > level_top and close < level_top (sweep and rejection) -> short; stop = level_top * 1.0045; T1 = level_mid, T2 = level_low. Sweep/rejection condition is inferred from the sketch, not stated.
- **Claimed:** Position tool shows RR 15.67 (planning number, not a result).
- **Source:** [How Liquidity Work](https://www.youtube.com/watch?v=xrHo8EIXwyE&t=53s) [00:53]

## Week Level (1)
### Fade the sweep of a marked week level / old swing high (shown, not explained)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** week level, old swing high as liquidity (magnet icon), buyer/seller levels, risk-reward ratio
- **Setup:** An old swing high is marked with a circle and labelled 'WEEK LEVEL'; magnet icon drawn above it to show price is drawn to that high.
- **Entry:** Short position box placed after price spikes above the week level and turns down (visual only; trigger candle not stated on screen).
- **Stop loss:** Red stop zone just above the spike high (position tool, values not legible).
- **Target:** Green target zone down toward the next lower horizontal (yellow) level; values not legible.
- **Filters:** None stated on screen.
- **Testable:** False — Not testable as shown: trigger not stated. Candidate to verify with audio: level = prior week high (or marked swing high); short when 1m bar high > level and close < level; stop above sweep high; target = nearest lower intraday swing level.
- **Claimed:** None
- **Source:** [How to Mark Perfect Trading Levels | Buyer & Seller Psychology](https://www.youtube.com/watch?v=ZSJA-O12bOg) [04:16]-[05:56]

## Support Level (1)
### Long from marked support line with tight stop (trade review)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** support level, range top as target, risk-reward ratio
- **Setup:** Price falls to a horizontal yellow support line at the bottom of a range (~4,416-4,418).
- **Entry:** Long at the support line (~4,416.5); trigger not shown.
- **Stop loss:** Stop 1.09 (0.025%) just below the line, amount 75.
- **Target:** Target 12.86 (0.291%) near the range top / prior highs (~4,429); RR 11.8; closed P&L 12.86, qty 229.
- **Filters:** None stated.
- **Testable:** False — Not testable as shown: how the support line is chosen is not stated on screen.
- **Claimed:** Position tool shows closed P&L 12.86 with risk/reward 11.8.
- **Source:** [How to Mark Perfect Trading Levels | Buyer & Seller Psychology](https://www.youtube.com/watch?v=ZSJA-O12bOg) [00:20]-[00:40]

## Candle Grouping (1)
### Small-candle base after sharp drop (visual)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** candle grouping, base after sell-off, reversal, rejection
- **Setup:** Sharp sell-off of several large red candles that stalls into a cluster of small-bodied candles at the low.
- **Entry:** Not stated. Visually the strong move up begins right after the small-candle cluster; cursor repeatedly placed at the top of the cluster and on the first big green candle.
- **Stop loss:** Not stated; the drawn outline extends below the cluster low.
- **Target:** Not stated; examples show price returning toward the start of the sell-off.
- **Filters:** None visible.
- **Testable:** False — Untestable as stated (rule not visible). Possible hypothesis: N large red bars followed by k bars with body < x% of average range, entry on close above cluster high, stop under cluster low. Not confirmed by speaker.
- **Claimed:** None
- **Source:** [The Most Powerful Candle](https://www.youtube.com/watch?v=5lTGYHh3fnY&t=72s) [01:12]

## Shakeout Candle (1)
### Fade the biggest counter-trend candle (stay on path)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** shakeout candle, trap candle, trend continuation, liquidity / stop hunt of shorts
- **Setup:** Market is moving in one direction (example: falling gold). Within that move a single candle appears against the move that is the biggest candle of the entire move (example: a large green candle in a downtrend, back up toward a broken level).
- **Entry:** After the big candle, if a red candle forms (opposite to the big candle, in the original direction), enter in the original direction (sell). He says entry is where it feels hardest to take the trade.
- **Stop loss:** Not stated verbally. On-screen position tool places the stop just above the big green candle's high (1.37 points, about 0.037%).
- **Target:** Not stated verbally. On-screen path arrow and position tool target a lower horizontal line labelled 'decent level' (about 7.37 points, 0.197%, risk/reward 5.38). Live order shows TP 3731.42.
- **Filters:** None stated beyond the candle being the largest of the whole move.
- **Testable:** True — In a downtrend (e.g. close < close[N] and lower highs), at bar i: green candle with range(i) == max(range) of the move since the swing high; if bar i+1 is red, sell at close of i+1; SL = high(i) (+buffer); TP = prior swing low / support or fixed RR (video shows ~5R). Mirror for uptrend with big red candle.
- **Claimed:** Live gold sell shown with floating P&L around +1,600 to +1,700 USD; speaker says he executed it in front of 20,000-25,000 live viewers (3 lots instead of 10) and mentions he earned 22 lakh rupees (context unclear).
- **Source:** [Chart Reading Secrets Nobody Teaches You](https://www.youtube.com/watch?v=5okqrdV_ZPM&t=18s) [00:18]

## 50% Of Big Candle (1)
### 50% of dominant candle reclaim
- **Style / TF:** intraday · 
- **Indicators / concepts:** 50% of big candle, fair value gap, dominance
- **Setup:** A very large red candle (largest seller dominance) after buyers lifted price from liquidity.
- **Entry:** If price recovers at least 50% of that big red candle, the buyer gains courage and the big seller has lost; speaker says if this high is touched and price exits above, the market will go to the next liquidity level.
- **Stop loss:** Not stated
- **Target:** Next liquidity level above (buyer's next target).
- **Filters:** Same logic in reverse for sellers.
- **Testable:** True — Identify largest red candle in the leg; trigger long when close > (open+close)/2 midpoint of that candle (or its high per [07:34]); target next untouched swing high. Whether trigger is the 50% line or the high is ambiguous.
- **Claimed:** None
- **Source:** [Advanced Liquidity Concepts Explained With Real-Life Example](https://www.youtube.com/watch?v=6rIAFIOySJo&t=263s) [04:23]

## Failed Seller (1)
### Buyer tolerates one red candle unless its low breaks
- **Style / TF:** intraday · 
- **Indicators / concepts:** failed seller, shooting star, low break invalidation
- **Setup:** Big seller failed (85-pip candle beaten) and liquidity touched; then a counter red candle/shooting star of about 50% the size (40-45 pips) appears.
- **Entry:** Expect the buyer who beat the 100% candle to also beat the ~50% candle; price should still go up to the upper liquidity. Only after that liquidity is reached expect a fall.
- **Stop loss:** Implied invalidation: if a following candle breaks the low of that red candle, the buyer cannot hold.
- **Target:** Upper liquidity level where buyers have not yet got proper liquidity.
- **Filters:** If the market truly wanted to fall it would already have fallen without this back-and-forth.
- **Testable:** True — After a long signal, if a red candle forms with size ~50% of the beaten big candle, hold while subsequent lows stay above its low; exit if low is broken. Target next untouched resistance.
- **Claimed:** None
- **Source:** [Advanced Liquidity Concepts Explained With Real-Life Example](https://www.youtube.com/watch?v=6rIAFIOySJo&t=503s) [08:23]

## Support Liquidity (1)
### Green candle just before support liquidity in uptrend
- **Style / TF:** intraday · 
- **Indicators / concepts:** support liquidity, resistance liquidity, trend vs sideways, fake failure
- **Setup:** Trend is up (buying side). Mark resistance liquidity above and support liquidity below. Price sweeps above resistance liquidity, prints a red candle/hammer and falls with several red candles toward support liquidity.
- **Entry:** Buy when a strong green candle forms slightly before price reaches/breaks the support liquidity.
- **Stop loss:** Below that green candle.
- **Target:** Next liquidity above (not quantified).
- **Filters:** Only in a trending market (not sideways); trend must be on the buy side.
- **Testable:** True — Uptrend; RL = prior swing high, SuL = prior swing low. After high > RL and >= 3 consecutive red bars, if a green bar with large body closes while low > SuL, buy; SL = green bar low; TP = high after sweep / next swing high.
- **Claimed:** None
- **Source:** [The Hidden Liquidity Pattern in Gold | Explained With Examples #trading](https://www.youtube.com/watch?v=bbojZ4Tis1s&t=95s) [01:35]

## Multi-Timeframe (1)
### 1H level sweep, 1M entry (top-down)
- **Style / TF:** scalping · 1h, 1m
- **Indicators / concepts:** multi-timeframe, support sweep, liquidity grab, range low
- **Setup:** 1h range with a horizontal support at the range low. A 1h candle wicks below the support.
- **Entry:** Drop to 1m; look for price to base / form lows (circled) below or at the level, then a move back up. Exact 1m trigger not shown.
- **Stop loss:** Not shown.
- **Target:** Hand sketch on 1h points back up into the range; 1m example rallies back to the 1h level / upper lines.
- **Filters:** None visible.
- **Testable:** False — Entry and stop not shown. Could be studied as: 1h close back above a range-low after a wick below it; on 1m enter on break above the recent 1m swing high; measure move back into the 1h range.
- **Claimed:** None
- **Source:** [1H to 1M Trading Strategy | Find Perfect Entries #trading ](https://www.youtube.com/watch?v=bWeogMpgvK4&t=22s) [00:22]

## Obvious Liquidity (1)
### Avoid trading the obvious liquidity level
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** obvious liquidity, hard liquidity, equal highs, liquidity sweep, breakout continuation
- **Setup:** Obvious horizontal high (prior swing high touched more than once) and a range low below it.
- **Entry:** Not stated. Visually, after price swept the range low and rallied, it broke and held above the obvious high rather than reversing from it.
- **Stop loss:** Not shown.
- **Target:** Not shown.
- **Filters:** Caption says to avoid common liquidity trades.
- **Testable:** False — Untestable as shown: no entry/stop/target rules visible. A hypothesis to test would be whether short entries on the first sweep of an obvious equal high fail more often than they succeed, but this is not stated by the speaker.
- **Claimed:** None
- **Source:** [Trade Hard Liquidity, Not Obvious Liquidity](https://www.youtube.com/watch?v=FhgxY0lRYbk&t=13s) [00:13]

## Panic Point In Trend (1)
### PPT - Panic Point in Trend (liquidity grab below support, resume trend)
- **Style / TF:** intraday · 1m
- **Indicators / concepts:** panic point in trend, liquidity grab, support break and reclaim, trend continuation, missed-bottom re-entry
- **Setup:** Market is in a trend (example: gold bullish/buying). It then forms a base ('surface') with support touched more than once. The bottom/first reversal has already been missed.
- **Entry:** When the market falls and breaks the low of that support, takes liquidity, and comes back in the original trend direction, that move back is the PPT entry (buy in an uptrend). Exact trigger candle is not specified.
- **Stop loss:** Not stated.
- **Target:** Not stated.
- **Filters:** Must be in the direction of the prevailing trend (he says PPT is a panic point but 'in trend').
- **Testable:** True — trend_up = close > close.shift(N) (or higher highs/higher lows); support = min(low) of a recent consolidation with >=2 touches; signal_long when low < support and close > support (wick below, close back above) while trend_up. SL/target must be chosen by the tester (e.g. below sweep low / fixed RR) because the video gives none.
- **Claimed:** None
- **Source:** [Master PP & PPT Strategy](https://www.youtube.com/watch?v=iFDWG1-54vU&t=36s) [00:36]

## Support Retest (1)
### Support-retest long with tight stop, target prior swing highs (TG1)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** support retest, subsequent candle, prior swing high targets, high RR
- **Setup:** After a sharp sell-off and choppy bounce, mark the low of the first drop / bounce base as support. Price returns to that support.
- **Entry:** Long at the support line when price touches it and the following candles turn green (title 'Subsequent Candle' suggests entry on the candle after the reaction candle; exact rule not shown).
- **Stop loss:** Just below the support / reaction low (box shows 1.59 points, 0.037%).
- **Target:** TG1 = prior swing high of the bounce (upper yellow line); a further level marked at the origin of the drop.
- **Filters:** None visible.
- **Testable:** True — support = low of the first large bearish candle's base (pivot low); when low <= support and the next candle closes green above support -> long at that close; SL = reaction low - small buffer; TP1 = highest pivot high since support formed. Definitions of the 'subsequent candle' are assumed, not shown.
- **Claimed:** Position tool: RR 6.59 at entry; Open P&L 6.87, RR 7.76 near TG1 (one example).
- **Source:** [Subsequent Candle Strategy 📈](https://www.youtube.com/watch?v=kHI5hBN_0uk&t=31s) [00:31]

## Entry Candle (1)
### Bearish entry candle after buyer attempts (breakdown candle)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** entry candle, full-body candle, buyer exhaustion, breakdown, hammer rejection
- **Setup:** Price has been going up / up-down repeatedly (buyers trying a lot), e.g. small pushes, a hammer, a weak two-sided candle near a swing high.
- **Entry:** Enter on the candle that has a solid, dark full body and drops unexpectedly after those buyer attempts (a clear-cut 'tumbling' red candle).
- **Stop loss:** Not stated.
- **Target:** Quick scalp momentum; no specific target given.
- **Filters:** Not a hammer and not a weak two-sided candle; the drop must be sudden after buyer trials.
- **Testable:** True — Bearish candle with body/range >= ~0.7 and body > k * avg body of last N bars; preceded by N bars of overlapping up/down candles near a local high (several higher-wick probes, possibly a hammer). Short at close; scalp exit after M bars or fixed R. Thresholds are not given by the speaker.
- **Claimed:** None
- **Source:** [Entry Candle](https://www.youtube.com/watch?v=mrETvakW7UY&t=4s) [00:04]

## Exhaustion (1)
### Exhaustion momentum then first red candle short
- **Style / TF:** scalping · 1m, 1d
- **Indicators / concepts:** exhaustion, momentum, reversal
- **Setup:** Market has made a strong, extended move up using its full 'fuel' (exhaustion momentum).
- **Entry:** When, after that exhausted move, a red candle forms, take the short there.
- **Stop loss:** Not stated in words; the on-screen short position box shows a small risk zone just above the top.
- **Target:** Not stated in words; on-screen box shows a larger reward zone below (biggest fall expected).
- **Filters:** Applies to any market per the speaker.
- **Testable:** True — Detect exhaustion: e.g. N-bar rate of change or count of consecutive bullish bars far above its rolling distribution. Signal = first bearish close after that. Short at close, SL above swing high, target multiple of risk. Thresholds are not given by the speaker.
- **Claimed:** Says he predicted the gold short at the top for this reason.
- **Source:** [Price Action Exhaustion Candle](https://www.youtube.com/watch?v=qbLOHtDLuXs&t=67s) [01:07]

## Ppt (1)
### PP-PPT: buy the first return to the base of the up-leg
- **Style / TF:** intraday · 5m, 15m
- **Indicators / concepts:** PPT, base retest, support retest, breakout base, failed retest
- **Setup:** Price makes an up-move from a base; a horizontal line is drawn at the price where that leg started (the breakout base). Price later pulls back all the way to this line.
- **Entry:** Not stated on screen; the drawn examples show the touch of the base line (circled) as the point after which price continues up.
- **Stop loss:** Not shown. A drawn failure case shows price going below the line and then being rejected when it comes back up to it.
- **Target:** Not shown; drawn continuation path goes well above the prior swing high.
- **Filters:** Examples are taken after a prior up-move (bullish context); an arrow from below points at the start of the hump in the opening diagram.
- **Testable:** True — base = close/low at the start of the most recent impulse leg (e.g. lowest low before N-bar rally of X%); wait for a later bar with low <= base and close > base; go long; stop and target not given (test e.g. stop below base, exit at prior swing high). Failure: if close < base and later rally to base is rejected, no long.
- **Claimed:** None
- **Source:** [PP PPT Strategy Explain](https://www.youtube.com/watch?v=Rf-ax96FkFE&t=6s) [00:06]

## Upper Wick (1)
### Early seller wick signals pattern break
- **Style / TF:** intraday · 
- **Indicators / concepts:** upper wick, seller footprint, pattern change
- **Setup:** A repeating pattern where each push up ends with a seller wick (candle goes up then falls back) followed by a drop; pattern repeated several times on both sides (buy low/short high worked ~5 times).
- **Entry:** No explicit entry. When the upper wick appears earlier in the push than in previous pushes (the first candle where the wick came early), expect the market to break the pattern and fall. Speaker did not take the sell side (reason not given).
- **Stop loss:** Not stated
- **Target:** The lower liquidity level (chart line, not specified).
- **Filters:** After a pattern has been obvious/repeated many times, the market is expected to change it.
- **Testable:** False — Partially codable: detect upper-wick candles at each swing attempt and compare at which bar of the leg the first wick appears; signal when it appears earlier than in prior legs. 'Earlier' and the wick size are not defined.
- **Claimed:** None
- **Source:** [Deep Candle Psychology | Explained With Real Examples](https://www.youtube.com/watch?v=RMVZzhA9_fU&t=147s) [02:27]

## Liquidity Magnet (1)
### Liquidity magnet: trade toward the nearer of support/resistance
- **Style / TF:** swing · 1d
- **Indicators / concepts:** liquidity magnet, support, resistance, target selection, directional bias
- **Setup:** Draw the support (lower liquidity) and resistance (upper liquidity) of the current structure.
- **Entry:** Determine which level price is nearer to. If nearer resistance, the magnet is up: look for trades toward resistance. If nearer support, the magnet is down: look for trades toward support. No specific entry trigger given.
- **Stop loss:** Not stated.
- **Target:** The nearer liquidity level: resistance when price is near resistance; at least support when price is near support.
- **Filters:** Trade only in the direction of the magnet.
- **Testable:** True — res = rolling_max(high, N); sup = rolling_min(low, N); if (res - close) < (close - sup): bias = long, target = res; else: bias = short, target = sup. Entry/stop must be chosen by the tester (video gives none); test as a bias filter (e.g. % of times price touches the nearer level before the farther one).
- **Claimed:** None
- **Source:** [Why Price Moves Towards Liquidity Magnets](https://www.youtube.com/watch?v=sfKQdkSTxTY&t=19s) [00:19]

## Virgin Levels (1)
### Best-level marking rules
- **Style / TF:** intraday · 
- **Indicators / concepts:** virgin levels, trend change level, biggest candles, minor vs major levels
- **Setup:** Mark levels on the completed chart (hindsight).
- **Entry:** Level selection only: (1) levels are not in sharp falls, they form at the retracement after a fall; (2) the best ('God') level is where the trend changed from bullish to bearish, ideally a structure containing 10-12 smaller levels; (3) mark every point where price rose then fell; (4) a level is valid only if no later price line intersects it (unused/untouched); (5) in a sharp fall, look at turning points with the biggest candles; (6) prefer the level whose subsequent fall was largest (1000-pip fall beats 290-pip fall).
- **Stop loss:** Not stated
- **Target:** Not applicable
- **Filters:** Avoid 'chhapri'/average levels when looking for five-star trades; minor levels are only for small retracements.
- **Testable:** True — Find swing highs (pivot) where trend flips; discard any whose price has been traded through since; score each by size of the move away from it; take highest-scoring as best level, others as minor.
- **Claimed:** None
- **Source:** [How to Find Perfect Liquidity Levels](https://www.youtube.com/watch?v=sLRv2LdDIzw&t=17s) [00:17]

## Best Level (1)
### Failed breakout at best level then CHoCH short
- **Style / TF:** intraday · 
- **Indicators / concepts:** 9 EMA (mentioned as any-strategy-works after the setup), best level, liquidity grab, failed breakout, change of character (CHoCH)
- **Setup:** Price rallies into the best (virgin, trend-change) level. Before touching it, sellers enter early and get stopped ('nautanki'); buyers are invited and show one of their biggest moves. Market makes up to three attempts at the level without breaking out and ejects the biggest buyer (example 150 pips).
- **Entry:** Do not short at the level blindly; be an observer. Enter after the level fails: once it breaks/falls and a proper CHoCH is confirmed (three attempts, big candle, no breakout, biggest buyer ejected). Speaker says after this even a 9 EMA strategy will be profitable.
- **Stop loss:** Not stated. Speaker says one or two stop-loss hits do not matter if you fought at the right place.
- **Target:** Level 1, then level 2 (next marked levels below); destiny described as 'much lower'.
- **Filters:** If the market intended a breakout, it would not eject such a large buyer; levels work only when combined with price action before the touch.
- **Testable:** True — At best resistance level: count touches within X of level (<=3) with no close above; when price closes below the low of the largest bullish leg's origin (buyer ejected / CHoCH), short; targets = next two marked support levels. X and CHoCH definition must be assumed.
- **Claimed:** Speaker claims 'any strategy, even 9 EMA, will give profit' after this setup; no figures.
- **Source:** [How to Find Perfect Liquidity Levels](https://www.youtube.com/watch?v=sLRv2LdDIzw&t=591s) [09:51]

## First Momentum (1)
### First red candle momentum from level
- **Style / TF:** intraday · 
- **Indicators / concepts:** first momentum, retest of high
- **Setup:** Price at a marked level.
- **Entry:** From the first red candle at the level expect about a 150-point (100-pip) fall. If price goes back to break the high again, expect another fall from there.
- **Stop loss:** Not stated
- **Target:** About 100 pips (stated as 150 points / 100 pips).
- **Filters:** Market can fall before the level or after it; depends on price action, past move, scenario, news and trend.
- **Testable:** False — Vague: 'first red candle' at level not defined; could test short on first red close within X of level with 100-pip target.
- **Claimed:** None
- **Source:** [How to Find Perfect Liquidity Levels](https://www.youtube.com/watch?v=sLRv2LdDIzw&t=360s) [06:00]

## Counter-Trend (1)
### Counter-trend short only after sideways chop then breakdown
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** counter-trend, consolidation, breakdown, change of character (CHoCH)
- **Setup:** Price at a level where a fall could start (shown at the swing-high level). Trade is against the prevailing trend.
- **Entry:** Do not short immediately; wait for the market to make one or two sideways/choppy candles ('khichdi') and then break down; then short. He adds the market may create a CHoCH there before a simple fall.
- **Stop loss:** Not stated verbally. On-screen short tool shows stop 3.46 points (0.071%) above the high.
- **Target:** Not stated verbally. On-screen target 4.83 points (0.099%).
- **Filters:** Applies only when trading against the trend.
- **Testable:** False — Vague: level is chosen visually and 'one or two chop candles' is not defined. Approximation would be: at a prior swing-high level, N small-range candles then close below their low -> short; but the speaker gives no stop/target rule.
- **Claimed:** None
- **Source:** [Liquidity Sikh Lo Guys!](https://www.youtube.com/watch?v=UK6IBnhRUek&t=44s) [00:44]

## Partial Exit (1)
### Three-lot scale-out (risk-free / profit / runner)
- **Style / TF:** intraday · 
- **Indicators / concepts:** partial exit, risk-free trade, liquidity target, trailing stop
- **Setup:** Any entry at a level (example: buy at a level with 100% quantity, $200 stop-loss).
- **Entry:** Not defined in this video (entry 'after seeing the level').
- **Stop loss:** Keep the original logical stop-loss unchanged on reversal trades (do not trail early). After 30% exit the effective risk drops to $140.
- **Target:** Lot 1: exit 30% at a decent move (~1:1.5 or 1:2) -> trade roughly risk-free. Lot 2: at the first liquidity level (logical target) exit 50% of the original (out of 70% remaining). Lot 3: hold remaining ~20% for big moves (up to 1:30); trail only after a certain level is touched.
- **Filters:** Trailing early is acceptable when entered mid-trend ('flowing Ganga'); not when catching tops/bottoms.
- **Testable:** True — pos=1.0; at +1.5R close 0.30; at next swing high/low (liquidity) close 0.50; remaining 0.20 keeps initial stop until price reaches e.g. +5R then trail. Liquidity = prior swing extreme.
- **Claimed:** Runner lot can sometimes make $1000-2000; claims 1:30 bookings.
- **Source:** [How to Manage Trading Quantity | Turn Every Trade Into a Risk-Free Trade #trading](https://www.youtube.com/watch?v=Xnz-hoOpxnA&t=23s) [00:23]

## Rising Channel (1)
### Opening gap-up call scalp with demand box (NIFTY)
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** two moving averages (type/period not shown), rising channel, gap-up open, breakout above prior swing high zone, demand zone, trendline, averaging/adding
- **Setup:** Futures 5m in a rising channel; open gaps above the prior swing-high zone toward the upper channel line, below a higher pink resistance zone.
- **Entry:** Buy ATM call (21600 CE) in the first minutes after open while the option holds a consolidation above its rising moving averages; add a second 1,800 lot near the purple demand box (~185-191).
- **Stop loss:** Not shown explicitly; purple demand box under the consolidation (~184-186 on the option) appears to be the invalidation area.
- **Target:** No fixed target shown; exited on a strong green 1m candle (~199-200) about 3 minutes after entry.
- **Filters:** Time-of-day: first ~10 minutes after market open (09:24-09:27 executions).
- **Testable:** True — At open: if futures open > prior swing-high zone (e.g., previous day high) and inside rising channel, go long; stop below first 1m consolidation low; exit on first wide-range bullish bar or after N minutes.
- **Claimed:** ₹29,985 on 3,600 qty (buy avg 190.76, sell avg 199.09).
- **Source:** [Quick scalping option trading #banknifty #nifty #sharemarket #stockmarket](https://www.youtube.com/watch?v=1DkU8h9KiIE) [00:00]-[00:58]

## Momentum (1)
### Buy ATM call on momentum breakout from tight consolidation
- **Style / TF:** scalping · unknown intraday (short, likely 1m)
- **Indicators / concepts:** two short moving averages (periods not shown), momentum, range breakout, tight consolidation, averaging into pullback, option buying
- **Setup:** BankNifty trades in a narrow flat range with small candles hugging the moving averages; separately, a range between drawn support and resistance zones is shown.
- **Entry:** After a large bullish breakout candle out of the flat range, buy the near-ATM call (51300 CE). Quantity was doubled (4,500 to 9,000) when the premium pulled back toward the moving averages and held.
- **Stop loss:** Not shown. Drawdown reached about -76,459 on 4,500 qty without exit.
- **Target:** Not shown; premium reached ~329 vs average 299.45.
- **Filters:** Weekly expiry contract (16 OCT). No time-of-day filter visible.
- **Testable:** True — On BankNifty 1m: range = last N bars with (max high - min low) < X points; breakout bar = close > range high AND body > k * ATR. Go long (call proxy) on next bar; optional add when price retests fast MA and closes above it. Stop/target must be assumed (e.g. below range low).
- **Claimed:** Open P&L shown about +2,65,987 on 9,000 qty (single trade).
- **Source:** [Banknifty mememtum scalping 🔥🔥 #trading](https://www.youtube.com/watch?v=1qvDjEFpHiE) [00:12]-[00:57]

## Breakdown Below Horizontal Level (1)
### Buy put after index futures breaks below a marked level (morning scalp)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (lengths not shown), breakdown below horizontal level, buying ATM/near-ATM puts, morning scalp
- **Setup:** Visible only: NIFTY futures 1-minute price trades below both moving averages and below a horizontal line at 21741.50, after a sharp fall from about 21770.
- **Entry:** Not stated. Long 21700 PUT (1,800 qty) is already open at about 109 while futures sit near 21690-21700, below the 21741.50 line.
- **Stop loss:** Not shown.
- **Target:** Not shown. The put is sold at market while futures are near 21677 (about 121 average sell price).
- **Filters:** Morning session; exits visible between 09:39 and 10:06 in the order book.
- **Testable:** False — Not codable from what is shown: no entry trigger, stop or exit rule. A guess such as 'buy put when 1m futures close below the level and both MAs' would be an assumption, not the video's rule.
- **Claimed:** P&L screen shows Rs 31,915 on the 21800 PUT trade and Rs 21,610 on the 21700 PUT trade, Rs 53,525 total for the day.
- **Source:** [Option scalping 🔥🔥 #trading #sharemarket #stockmarket #banknifty #nifty](https://www.youtube.com/watch?v=3ZiURi-UFMg) [00:00]-[00:34]

## Falling Trendline Resistance (1)
### Opening put scalp on 15m trendline rejection with EMA 9
- **Style / TF:** scalping · 15m, 1m
- **Indicators / concepts:** EMA 9, second moving average (red, likely MA 15 per Part 3), trendline, falling trendline resistance, rejection at open, option buying, momentum
- **Setup:** BANKNIFTY 15m: falling trendline drawn from previous day's swing high; price rallies into it and gets rejected at the open (09:15 candle), with price turning below EMA 9. Put option 1m chart trending up above EMA 9.
- **Entry:** Buy near-ATM put (44900 PE) with a limit order on a small pullback in the option (limit 274.2, filled 273.75) shortly after the open.
- **Stop loss:** Not shown (SL/SL-M fields visible but trigger left at 0).
- **Target:** Not stated; exited at market at 285.66 (~+12 points) about 4 minutes after entry.
- **Filters:** First 15 minutes of session (09:15-09:30 IST); underlying at falling trendline resistance.
- **Testable:** True — Underlying 15m: compute trendline through two prior swing highs; at 09:15-09:30 if high >= trendline and 1m close < EMA9 -> buy ATM put (or short underlying). Exit at fixed +~12 option points / ~4% or time stop ~5 min. Trendline construction is discretionary; thresholds inferred.
- **Claimed:** Single trade: 900 qty, 273.75 -> 285.66, P&L +10,716.75.
- **Source:** [Scalping strategy 🔥🔥 #stockmarket #nifty #trading #banknifty #intradaytrading #scalping](https://www.youtube.com/watch?v=BDZ0qTE-8cc) [00:00-00:58]

## Btst (Buy Today Sell Tomorrow) (1)
### BTST call buy in strong uptrend
- **Style / TF:** swing · 1d, 15m
- **Indicators / concepts:** two moving averages (settings not shown), BTST (buy today sell tomorrow), uptrend, support zone, option buying
- **Setup:** NIFTY in a steep uptrend with price above two rising moving averages; a small pink zone is marked just below the latest few topping candles.
- **Entry:** Buy NIFTY 14 DEC (weekly expiry) CALL near the close on 13 Dec and hold overnight; exact trigger not stated.
- **Stop loss:** Not shown.
- **Target:** Not shown; position exited next day (exit price unreadable).
- **Filters:** Trade taken the day before weekly expiry; uptrend context.
- **Testable:** False — No explicit rule visible. Rough approximation only: if daily close > both MAs and MAs rising, buy at close, sell at next open/day; unconfirmed without audio.
- **Claimed:** None
- **Source:** [Btst trade 14th dec #livetrading #optionstrading #banknifty #nifty50](https://www.youtube.com/watch?v=CdmzQ_vkuG4) [00:00-00:55]

## Falling Trendline (1)
### Short on breakdown, then short again on retest of broken trendline
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** EMA (two, lengths not labelled), falling trendline, supply zone, break and retest, lower high
- **Setup:** BANKNIFTY under a falling trendline from a swing high, price below EMAs, pink supply zone marked.
- **Entry:** First short box at the breakdown candle from the zone; second short box where price pulls back up to a broken small rising trendline / pink zone.
- **Stop loss:** Red stop box above each entry (above the zone); values not readable.
- **Target:** Green target box below; first box label shows a risk/reward around 4.4 (blurry).
- **Filters:** None visible.
- **Testable:** False — Zones and trendlines hand-drawn; values blurry; no exact trigger. Approximation would need swing-based trendline detection.
- **Claimed:** Positions screen total about ₹5,10,636 for the day.
- **Source:** [Scalping 🔥🔥 #trading #banknifty #nifty #scalping](https://www.youtube.com/watch?v=f51vF8I2fgw) [00:25]-[00:39]

## Rising Trendline Support (1)
### Buy pullback to rising trendline / zone on 5m
- **Style / TF:** intraday · 5m
- **Indicators / concepts:** two moving averages (settings not shown), trendline, rising channel, rising trendline support, pullback, support zone, channel
- **Setup:** BANKNIFTY 5m making higher lows along a rising trendline drawn from the session swing low; price above two moving averages; shaded demand zones below.
- **Entry:** Sketched expectation: after the up-move, wait for a pullback toward the rising trendline / zone, then look for continuation up (exact trigger not stated).
- **Stop loss:** Not shown (implied below the trendline, not stated).
- **Target:** Not shown; price later reached the upper channel line ~43,760-43,770.
- **Filters:** Trend up (higher lows, price above MAs).
- **Testable:** False — Trendline and zones are hand-drawn; no explicit trigger. Approximation: in 5m uptrend (close > EMA fast > EMA slow), buy when low touches a linear regression/swing-low trendline and the bar closes green; unconfirmed.
- **Claimed:** None
- **Source:** [Happy Diwali everyone 🪔🎇❣️ #banknifty #nifty #nifty50 #trading #trader #sharemarket #stockmarket](https://www.youtube.com/watch?v=G3tu8-ACvQs) [00:04-00:58]

## Rising Trendline Break (1)
### 3 PM trendline-breakdown put buy (BankNifty futures 1m)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (type/period not shown), rising trendline break, supply zone, support zone break, expiry-week option buying, pyramiding, trailing stop
- **Setup:** Around 3 PM, BANKNIFTY futures 1m chart consolidating in a rising wedge below a pink resistance zone, with a small pink support zone at the trendline.
- **Entry:** Buy ATM-ish put (46100 PE) after a strong red candle closes below the rising trendline and support zone; add a second lot when the put pulls back and holds near its moving averages.
- **Stop loss:** Sell stop-limit placed below the recent put swing low (~369-384 on the option), later raised to ~384-385.
- **Target:** No fixed target shown; exited into a sharp spike in the put (~469-480).
- **Filters:** Time-of-day: 3 PM (late session), 2 days before weekly expiry.
- **Testable:** True — On index futures 1m after 15:00: fit rising trendline from swing lows; if close < trendline and close < recent support zone with a large-range red bar, go short (proxy for long put); stop above breakdown bar high or below put swing low; trail; exit at session end or on spike.
- **Claimed:** P&L screen total ₹69,350 for the shown positions (one row -₹21,945).
- **Source:** [3pm Hero zero 🔥🔥 #trading #sharemarket #stockmarket #banknifty #nifty #scalping](https://www.youtube.com/watch?v=h-cAk7QcJ44) [00:04]-[00:57]

## Expiry-Day Scalping (1)
### Expiry-day ATM put buy on premium reversal above MAs, exit on break of prior high
- **Style / TF:** scalping · unknown intraday (short, likely 1m)
- **Indicators / concepts:** two short moving averages on the option chart (periods not shown), expiry-day scalping, option buying, premium reversal, prior-high zone, momentum exit
- **Setup:** Expiry day; ATM put premium has been falling and makes a low (~95) while the index makes a lower high and turns down.
- **Entry:** Buy the ATM put (81500 PE, 5,000 qty) at market once the premium candles close back above the short moving averages after the low.
- **Stop loss:** Not shown.
- **Target:** Pink zone drawn at the prior premium high (~141); the trade was exited after the premium spiked through that zone to ~150-156.
- **Filters:** Weekly expiry day (11 OCT contract). No other filter visible.
- **Testable:** True — On index 1m (proxy): after a lower high, enter short when close < fast MA and fast MA turns down; exit when price breaks prior swing low by >= x points (equivalent to put premium breaking prior high). Option-premium version needs option OHLC; stop must be assumed.
- **Claimed:** Open P&L about +2,07,894 at peak; exit around +1,78,144 on 5,000 qty (single trade).
- **Source:** [Sensex expiry scalping 🔥#trading #sensex](https://www.youtube.com/watch?v=h5OKLm0_-OA) [00:03]-[01:00]

## Momentum Continuation (1)
### Wait for pullback to MAs after strong rally (no FOMO chase)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (type/period not shown), momentum continuation, pullback entry, avoid FOMO, trailing stop, horizontal zone
- **Setup:** Strong bullish impulse with price well above two rising moving averages; do not buy into the extended vertical candles.
- **Entry:** After a red pullback candle retraces toward the moving averages, buy at market (entry ~68,862 shown).
- **Stop loss:** Initial stop ~0.08% below entry (51.8-54.3 points, below the pullback/MAs); later moved up to ~0.03% (19.5 points) once price moved in favour.
- **Target:** ~0.29% above entry (199 points); RR shown 3.66-3.96, rising to 10.21 after tightening the stop.
- **Filters:** Trend must be up (price above both MAs); a purple horizontal zone above/near prior swing high is marked and price breaks through it.
- **Testable:** True — uptrend: close > EMA_fast > EMA_slow and last K bars strongly bullish; wait for first red candle (close < open) whose low is near EMA_fast; buy next bar open; stop = entry*(1-0.0008) or below pullback low; target = entry*(1+0.0029) (~3.7R); optional: move stop to entry-0.03% after price gains X. MA periods unknown - parameterise.
- **Claimed:** Open P&L on screen rose from 13.9 to 102.9 then 161.4 (RR-tool units) on qty ~4.6-12.8; no final booked P&L shown.
- **Source:** [Avoid entering in FOMO #bitcoin #cryptocurrency #trading #scalping](https://www.youtube.com/watch?v=hizNnGf_Ggw) [00:31]-[00:58]

## Impulse Move (1)
### Option premium pullback buy after impulse spike (EMA 9)
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** EMA 9, second slower moving average (settings not visible), impulse move, pullback entry, limit order below market, stop-loss order
- **Setup:** Visually: ATM-ish BANKNIFTY call premium consolidates ~45-60 from 9:30-10:00, then makes a sharp impulsive rally to ~103 around 10:05; price pulls back while still above the rising 9 EMA.
- **Entry:** Limit buy 900 qty placed on the pullback (initially 86.8, modified to 82.65); filled at 82.65 (BANKNIFTY 10th AUG 45000 CE).
- **Stop loss:** A sell order with trigger price 75.35 (limit 75.35) shown as 'TRIGGER PENDING' after entry - roughly 7.3 points below entry, near/below the 9 EMA area. Rule not stated.
- **Target:** Not shown; video ends with position open (+945 at 83.70, then +495 at 83.20).
- **Filters:** Expiry-day option (10th Aug weekly), first hour of session (~10:00-10:10 IST).
- **Testable:** False — Entry/exit logic not stated (audio pending). A possible approximation: on option premium 1m bars, after a bar range > k*ATR impulse, place limit buy at pullback toward EMA9 with stop ~9% below entry - but this is inferred from visuals only.
- **Claimed:** Positions screen shows +945 open P&L on this trade and +10,716.75 realized from an earlier trade (total +11,661.75); later +11,211.75.
- **Source:** [quick scalping #stockmarket #trading #nifty50 #banknifty #intradaytrading #scalpingstrategy](https://www.youtube.com/watch?v=ipIhRL_1Xl8) [00:09]-[00:58]

## Trend Reversal (1)
### Next-day reversal long after a full-day downtrend (as shown)
- **Style / TF:** scalping · unknown (intraday, likely 1m-3m)
- **Indicators / concepts:** two moving averages (type/length not labelled), trend reversal, risk-reward position tool
- **Setup:** Previous session in a persistent downtrend with price below both moving averages; next session price turns up sharply from the lows and crosses above both moving averages.
- **Entry:** Long during the reversal leg on the next morning (boxes drawn at about 09:33 and about 09:42-09:46). Exact trigger not visible.
- **Stop loss:** Tight stop just below entry: shown as 0.11% (50.15 points) on trade 1 and 0.08% (37.55 points) on trade 2.
- **Target:** Fixed RR target: 0.29% (137.70 points, RR 2.75) on trade 1 and 0.25% (119.85 points, RR 3.19) on trade 2.
- **Filters:** Morning session after the open; the move faded later and dropped sharply around 10:45-11:00, after the targets.
- **Testable:** True — Approximation only: if prior day close < prior day open and close below MA_fast and MA_slow for most of the day; on next day, go long when close crosses above both MAs before 10:00; stop = entry*(1-0.001); target = entry + 2.75*(entry-stop); exit at target, stop or 15:15. MA type/length and exact trigger must be guessed.
- **Claimed:** P&L table shows four lines totalling about ₹1,88,706 (rows: 81,375.75; 78,515.25; 40,644.75; -11,829.75); not linked to specific chart trades.
- **Source:** [Reversal trade 🔥🔥#banknifty #nifty #sharemarket #stockmarket #scalping](https://www.youtube.com/watch?v=iqgN0p7Ah1g) [00:35]-[00:56]

## Short Covering (1)
### Expiry-day short-covering breakout from post-fall base (visual only)
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** two short moving averages (periods not shown), short covering, range breakout, consolidation after sell-off, expiry day
- **Setup:** Visible on chart: SENSEX falls sharply below its moving averages, then trades sideways in a narrow base; two horizontal zones are drawn at the base high and base low while the moving averages flatten down onto price.
- **Entry:** Not stated. Visually, a call option is bought (avg 484.91) as SENSEX breaks above the upper pink zone with a large green candle.
- **Stop loss:** Not stated or drawn. The lower pink zone at the base low is the only other marked level.
- **Target:** Not stated. Call position closed at avg 628.43 (about +143 points per unit) during the spike; option high ~730.
- **Filters:** Overlay says expiry-day trading (SENSEX expiry).
- **Testable:** True — On 5m: after a drop of >X% within N bars, define base_high/base_low over last M bars with range < Y%; long (or buy ATM call) when close > base_high; stop below base_low. X, N, M, Y not given; values must be tuned.
- **Claimed:** Call leg P&L +2,87,035 (buy 484.91, sell 628.43). Day total shown +87,587 after a -2,01,550 losing trade.
- **Source:** [Sensex scalping 🔥🔥 #trading #stockmarket](https://www.youtube.com/watch?v=k5xBgXjhfMA) [00:01]-[01:09]

## Impulse Then Pullback (1)
### BANKNIFTY 5m pullback trendline-break call scalp
- **Style / TF:** scalping · 5m, 1m
- **Indicators / concepts:** 2 short moving averages (type/length not visible), impulse then pullback, descending trendline break, ATM option buying
- **Setup:** BANKNIFTY index 5m: strong bullish impulse candle(s) to a swing high in the morning, then a few-candle pullback toward the moving averages (index ~47,300-47,460).
- **Entry:** Buy the call option when a green 5m candle closes above the descending trendline drawn from the swing high across the pullback highs (00:31-00:41). Option 1m chart at entry is pulled back to its moving averages.
- **Stop loss:** Not shown. On the option chart a dashed line/marker sits near 329-331 below entry at 00:03-00:10 (possibly a stop level); not confirmed.
- **Target:** Not stated; exit after about 34 seconds at ~362 (+14 points per lot on the option).
- **Filters:** Morning session (orders at 10:09 IST); weekly expiry contract (06 MAR) traded on 04 MAR.
- **Testable:** True — On BANKNIFTY 5m: find swing high after an impulse leg; fit line through pullback lower highs; long when close > trendline value and close > short EMAs; exit at fixed points or first bar. Use index as proxy for the option.
- **Claimed:** Single trade +50,730 (3,600 qty, 347.96 -> 362.05); day total +73,327.50 shown.
- **Source:** [Quick scalping #banknifty #nifty #trading #scalping #intradaytrading](https://www.youtube.com/watch?v=QdqhoHYO0jU&t=31s) [00:31]

## Bear Flag / Rising Channel (1)
### Rising channel after sell-off on futures -> short call on 1m trendline break
- **Style / TF:** scalping · 5m (futures), 1m (call option)
- **Indicators / concepts:** two moving-average lines (type/length not visible), bear flag / rising channel, trendline break, option selling, trailing stop
- **Setup:** BANKNIFTY futures 5m: strong down move below falling MAs, followed by a shallow rising parallel channel (two up-sloping lines plus a dashed midline), 00:04-00:16.
- **Entry:** Sell the 46600 CE (900 qty) at market about 475.45-475.60 (partial-fill notifications at 00:12). The 1m call chart shows a rising trendline under the bounce, and the call breaks below it and the MAs (00:25-00:40).
- **Stop loss:** Buy StopLimit at about 484.05 ('Stop: 10.05 (2.12%)'). Trailed to about 469-471 once price fell (00:40), then to about 440.9 after the big red candle (00:52-00:54).
- **Target:** Initial 'Target: 28.25 (5.64%)', R:R 2.86, later extended to Buy Limit about 423.75 (R:R 4.89 shown).
- **Filters:** Morning session ('LIVE MORNING SCALPING'). Trade in the direction of the futures down move.
- **Testable:** False — Futures leg partially codable: after a large bearish move, detect a rising parallel channel (higher lows and highs with a small slope) on 5m while below falling MAs, and signal a short on a break of the channel's lower line. The exact trigger is not visible (entry occurred inside the channel), and the option leg needs premium data.
- **Claimed:** Single trade: open P&L about +27,375 at 00:54. An earlier trade in the clip closed at -1.55 points.
- **Source:** [Banknifty option scalping 🔥🔥#scalping #banknifty #nifty #intradaytrading](https://www.youtube.com/watch?v=RBXqzpLennE&t=4s) [00:04]

## Descending Trendline Resistance (1)
### BTC trendline-confluence short with tight stop and ~7R target (visual only)
- **Style / TF:** scalping · intraday (exact timeframe not readable)
- **Indicators / concepts:** short moving averages (two thin lines, periods not shown), trendlines, descending trendline resistance, rising trendline break, support zone, high risk-reward, trailing stop to profit
- **Setup:** Visible on chart: price bouncing up along a steep rising trendline into a falling trendline drawn from earlier highs.
- **Entry:** Not stated. Visually, short placed around 70,176 when price rejects at the falling trendline and breaks below the rising trendline.
- **Stop loss:** Stop just above the bounce high at ~70,243: tool label 'Stop 67.5 (0.10%)'. Later moved down to ~70,036 (below entry, label 'Stop Loss +1,368.95', i.e. locked profit) after price broke lower.
- **Target:** Take-profit ~69,675: tool label 'Target 500.6 (0.71%)'; 'Risk/Reward Ratio 7.42'.
- **Filters:** A purple horizontal support zone near 69,900 is marked; price paused there before continuing down.
- **Testable:** True — Detect falling trendline from last 2 swing highs and rising trendline from last 2 swing lows; when price touches falling line and closes below rising line -> short; stop = bounce high (+buffer); target = entry - 7.4*risk; after price breaks next support level, move stop to entry - k*risk. Trendline pivots and k not specified.
- **Claimed:** Title claims 'small risk & big reward'; open short P&L rises from ~+400 to ~+4,108 during the clip; target not hit on screen.
- **Source:** [Small risk big reward 🔥🔥](https://www.youtube.com/watch?v=rJfeQZ-_buA) [00:00]-[01:00]

## Ema Crossover (1)
### 9/15 EMA crossover scalp (5m NIFTY)
- **Style / TF:** scalping · 5m
- **Indicators / concepts:** EMA 9 (close), EMA 15 (close), EMA crossover, crossover angle ~30 degrees, swing-based stop, 1:2 risk-reward
- **Setup:** 9 EMA crosses the 15 EMA and both start sloping in the trade direction; diagram labels the separation angle as ~30 degrees (drawn for both an upward and a downward cross). Replay longs taken with price above both EMAs after a turn up; shorts with price below both EMAs after a turn down.
- **Entry:** Visually: enter after a candle closes beyond both EMAs once the 9 EMA has crossed the 15 EMA (long above / short below). Exact trigger wording not available without audio.
- **Stop loss:** Diagram places SL beyond the prior swing (wavy line labelled SL). Replay examples: stops of 22.40 pts (May 19 '23 long), 11.35 pts (Jun 2 '23 longs), 11.85 pts (Jun 9 '23 shorts).
- **Target:** About 2R: May 19 long target 45 pts (RR 2.01); Jun 2 long target 21.85 pts (RR 1.93); Jun 9 short target 23.20 pts (RR 1.96); one Jun 9 short closed at 20.55 pts (RR 1.73).
- **Filters:** Crossover should be steep (~30 degree angle) rather than flat; trade via ITM or ATM options, not OTM.
- **Testable:** True — On 5m OHLCV: ema9=EMA(close,9); ema15=EMA(close,15). Long when ema9 crosses above ema15 and close > max(ema9,ema15); SL = recent swing low (e.g. lowest low of last N bars); target = entry + 2*(entry-SL). Short mirror. Optional angle filter: slope of ema9 over k bars above threshold. Angle threshold and swing lookback are not specified on screen.
- **Claimed:** None
- **Source:** [Scalping Strategy || 9 and 15 EMA strategy || The Trade Room || ENGLISH SUBTITLE || #banknifty](https://www.youtube.com/watch?v=RMwUsnJB40c) [03:01]-[03:51] diagram; [09:24]-[15:07] replay trades

## Pin Bar (1)
### Pin bar at support / moving averages -> long to next zone
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** two moving averages (type/period not shown), pin bar, support zone, pullback in uptrend, resistance zone target, high RR
- **Setup:** Uptrend with price above two moving averages; price pulls back into a marked horizontal support zone that coincides with the moving averages.
- **Entry:** Pin bar (long lower wick, small body near the top) forms at the support zone/MAs; enter long after it (entry at the circled low-area candle shown).
- **Stop loss:** Just below the pin bar low; RR-tool stops shown 11.5 (0.02%) and 23.2 (0.04%).
- **Target:** Next purple resistance zone above; target shown 500.6 (0.84%) and 409.0 (0.69%); RR shown 3.19, 17.63, 21.58, 43.53 in different tool placements.
- **Filters:** Trade in direction of trend (price above MAs); intermediate zone (prior highs) must be broken on the way to target.
- **Testable:** True — pin_bar = (min(open,close)-low) >= 2*abs(close-open) and (high-max(open,close)) <= 0.3*(high-low) and body in upper third; support = prior consolidation zone or EMA_fast/EMA_slow band; long when pin_bar low touches support and close > EMA_slow; stop = pin low - tick; target = next swing-high resistance zone (or fixed R multiple). Parameters for zones/MAs are assumptions.
- **Claimed:** Total unrealised P&L on screen rose from 295.18 to 559.78 USD across two positions (one +6.68%, one +27.35% on margin); RR ~17-21 claimed on the RR tool.
- **Source:** [Best entry candle 🔥🔥#bitcoin #cryptocurrency #crypto #scalping](https://www.youtube.com/watch?v=slUuTYS7RUQ) [00:06]-[00:54]

## Option Buying (1)
### 1m option scalp with EMA 9 / MA 15 trend
- **Style / TF:** scalping · 1m
- **Indicators / concepts:** EMA 9, SMA 15, option buying, trend following, moving average alignment, stop-loss market order
- **Setup:** Underlying BANKNIFTY 1m trending down below EMA 9 and MA 15 (both sloping down, EMA 9 below MA 15); the put option 1m chart trending up with price above EMA 9 > MA 15.
- **Entry:** Buy the ATM-ish put (44700 PE) via limit order near the EMA 9 on a small pullback (filled at 258.65 after price had touched ~275).
- **Stop loss:** SL-M order placed at 243.5 (below EMA 9 / near MA 15 on the option chart); a modify-sell at 224.15 also shown.
- **Target:** Not stated; exited at 273.28 (about +14.6 points) as price pushed toward ~275-280.
- **Filters:** Morning session (~10:30-10:45 IST); strong directional trend on underlying.
- **Testable:** True — On 1m bars of the option (or inverse of underlying): ema9=EMA(close,9), ma15=SMA(close,15). Long when ema9>ma15, both rising, and low touches/near ema9 (pullback); stop = below ma15 (or fixed ~15 points); exit on fixed target ~+15 points or close<ema9. Entry/exit specifics inferred from screens, not stated.
- **Claimed:** Single trade: 450 qty bought 258.65, sold 273.28 (+6,592 shown). Day total P&L +26,083.50 across 44700 PE, 44900 PE, 45000 CE.
- **Source:** [scalping strategy 🔥 #stockmarket #trading #nifty #banknifty #intradaytrading #scalpingstrategy](https://www.youtube.com/watch?v=u7Npiub4iAA) [00:00-00:58]

## Trend Pullback (1)
### Buy call on pullback to 9/15 EMA in uptrend
- **Style / TF:** scalping · 
- **Indicators / concepts:** EMA 9, EMA 15, trend pullback, trendline support, EMA support
- **Setup:** Spot (BANKNIFTY) in an uptrend with price above the 9 and 15 EMAs and above a rising trendline; price pulls back to the EMAs/trendline.
- **Entry:** Visually: call option bought while spot sits on the rising trendline/EMAs and the option candle is touching its 9/15 EMAs. Exact trigger candle not stated.
- **Stop loss:** Not shown.
- **Target:** Not shown; trade exited after a strong bullish candle (premium ~134 to ~151-168).
- **Filters:** None visible.
- **Testable:** True — ema9=EMA(close,9); ema15=EMA(close,15); uptrend = ema9>ema15 and close>ema15; signal long when low<=ema9 (pullback touch) and close>ema15 in uptrend; SL/target must be assumed (e.g. below ema15 / fixed R) since not shown.
- **Claimed:** Single trade shown: position P&L +90,516.75 at exit; day positions total ₹1,84,333.50.
- **Source:** [Power of 9/15 ema 🔥🔥 #trading](https://www.youtube.com/watch?v=xMuD2ueoN-8) [00:01]-[00:30]
