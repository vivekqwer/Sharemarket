# Knowledge extraction schema

For each transcript `data/knowledge/text/<key>.txt`, write `data/knowledge/extracted/<key>.json` (UTF-8, English):

```json
{
  "key": "<channel>__<videoId>",
  "title": "...",
  "video_type": "strategy_lesson | market_analysis | live_trade_review | psychology | competition | promo | story | other",
  "markets": ["NIFTY", "BANKNIFTY", "stocks-IN", "gold", "bitcoin", "nasdaq", "forex", "..."],
  "usefulness": 0-5,                       // 5 = concrete, testable trading rules; 0 = promo/no content
  "summary": "3-5 sentence English summary of what is taught",
  "strategies": [
    {
      "name": "short descriptive name",
      "style": "intraday | swing | positional | scalping | long-term",
      "timeframes": ["5m", "15m", "1h", "1d", "1w"],
      "indicators": ["VWAP", "EMA 20", "RSI 14", "Fibonacci", "..."],
      "concepts": ["liquidity sweep", "order block", "break of structure", "..."],
      "setup": "market conditions that must be true before looking for entry",
      "entry": "exact entry trigger as stated",
      "stop_loss": "exact stop-loss rule",
      "target": "exact target / exit rule (incl. RR ratio if mentioned)",
      "filters": "time-of-day, trend, volume, news, session or other filters",
      "testable": true,                    // can it be coded from OHLCV data alone?
      "code_hint": "pseudo-code using OHLCV/indicators if testable, else why not",
      "claimed_performance": "any win-rate/profit claims, verbatim meaning, or null",
      "timestamp": "[mm:ss] where explained"
    }
  ],
  "risk_management": ["position sizing / max loss / RR rules stated"],
  "psychology": ["discipline / emotion / habit rules stated"],
  "market_views": [{"asset": "...", "view": "...", "levels": "...", "date_context": "..."}],
  "system_ideas": ["ideas that could improve an automated signal platform (alerts, filters, features)"],
  "caveats": ["anything vague, contradictory, untestable, or promotional"]
}
```

Rules
- Extract only what the speaker actually says. Do not invent rules or fill gaps with general trading knowledge.
- If a rule is vague, record it as said and note it under `caveats`.
- Charts shown on screen are not in the transcript; mark visual-only references as untestable.
- No verbatim copying of long passages; paraphrase in English.
