# Backtest Results

Daily tests since 2015-01-01 on current index members (survivorship bias: results look better than reality).
Entry next bar open, stop first if both hit, 0.05% round-trip cost, max 20 bars (daily) / same session (5m).
**A strategy passes only if avg R beats the random baseline of the same market by a clear margin with enough trades.**

## NSE Nifty500

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| random_baseline | 1d | 69476 | 39.2 | 0.037 | 1.06 | 154.2 | 42.1 | 35.8 |
| random_long | 1d | 68635 | 41.8 | 0.1 | 1.18 | 87.6 | 41.8 | nan |
| pdl_sweep_reversal | 1d | 125335 | 34.5 | 0.005 | 1.01 | 440.1 | 38.0 | 32.2 |
| equal_lows_sweep | 1d | 17132 | 33.4 | -0.02 | 0.97 | 501.1 | 36.9 | 30.9 |
| zone_wick_rejection | 1d | 25387 | 33.5 | 0.013 | 1.02 | 171.6 | 37.2 | 30.6 |
| fib_golden_zone | 1d | 31825 | 49.7 | 0.02 | 1.04 | 122.2 | 52.4 | 46.1 |
| breakout_retest | 1d | 54777 | 35.0 | 0.001 | 1.0 | 304.1 | 37.6 | 32.8 |
| direct_breakout | 1d | 50885 | 38.5 | 0.002 | 1.0 | 245.7 | 41.0 | 35.3 |
| engulfing | 1d | 71672 | 35.1 | 0.016 | 1.02 | 201.0 | 38.8 | 33.0 |
| engulfing_trend | 1d | 12238 | 36.1 | 0.032 | 1.05 | 151.0 | 38.9 | 34.0 |
| pin_bar | 1d | 93539 | 34.2 | 0.03 | 1.05 | 177.5 | 37.6 | 31.7 |
| pin_bar_trend | 1d | 19249 | 35.3 | 0.044 | 1.07 | 145.8 | 37.9 | 32.5 |
| star3 | 1d | 27510 | 38.6 | 0.036 | 1.06 | 103.1 | 40.9 | 35.1 |
| fvg_retest | 1d | 106397 | 34.7 | -0.03 | 0.95 | 3248.3 | 37.3 | 32.0 |
| fake_breakout | 1d | 50451 | 34.9 | 0.003 | 1.0 | 273.5 | 38.6 | 32.6 |
| inside_bar_breakout | 1d | 40115 | 39.2 | 0.019 | 1.03 | 156.6 | 42.6 | 36.0 |
| weekly_200ma_touch | 1w | 1172 | 50.3 | 1.339 | 4.14 | 8.0 | nan | nan |
| random_weekly | 1w | 5323 | 46.5 | 0.945 | 2.97 | 14.6 | nan | nan |

## US S&P500

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| random_baseline | 1d | 92064 | 36.6 | -0.036 | 0.94 | 3399.1 | 41.1 | 30.9 |
| random_long | 1d | 88557 | 42.8 | 0.126 | 1.23 | 46.3 | 42.8 | nan |
| pdl_sweep_reversal | 1d | 169692 | 35.1 | -0.025 | 0.96 | 4208.8 | 39.3 | 31.4 |
| equal_lows_sweep | 1d | 23850 | 36.1 | -0.035 | 0.95 | 858.7 | 41.5 | 33.3 |
| zone_wick_rejection | 1d | 28193 | 34.9 | -0.015 | 0.98 | 667.9 | 38.4 | 31.4 |
| fib_golden_zone | 1d | 38663 | 47.0 | -0.039 | 0.92 | 1550.4 | 51.2 | 41.3 |
| breakout_retest | 1d | 77266 | 33.3 | -0.077 | 0.89 | 6045.8 | 36.6 | 29.6 |
| direct_breakout | 1d | 71398 | 36.9 | -0.005 | 0.99 | 807.8 | 40.9 | 31.6 |
| engulfing | 1d | 79750 | 34.7 | -0.03 | 0.95 | 2480.3 | 39.1 | 31.0 |
| engulfing_trend | 1d | 12880 | 35.6 | -0.015 | 0.98 | 301.0 | 39.6 | 30.2 |
| pin_bar | 1d | 127345 | 34.1 | -0.036 | 0.95 | 4662.9 | 37.4 | 30.4 |
| pin_bar_trend | 1d | 26232 | 35.5 | -0.017 | 0.97 | 605.4 | 38.6 | 30.2 |
| star3 | 1d | 40283 | 36.2 | -0.026 | 0.96 | 1077.3 | 39.6 | 32.3 |
| fvg_retest | 1d | 142585 | 35.2 | -0.076 | 0.88 | 10886.9 | 38.4 | 31.5 |
| fake_breakout | 1d | 72371 | 35.6 | -0.012 | 0.98 | 903.5 | 41.3 | 32.1 |
| inside_bar_breakout | 1d | 47470 | 37.5 | -0.023 | 0.96 | 1288.2 | 41.7 | 32.4 |
| weekly_200ma_touch | 1w | 1913 | 58.3 | 0.916 | 3.55 | 10.7 | nan | nan |
| random_weekly | 1w | 6184 | 52.8 | 0.586 | 2.46 | 17.0 | nan | nan |

## SGX STI

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| random_baseline | 1d | 5284 | 37.5 | -0.024 | 0.96 | 190.9 | 39.0 | 35.9 |
| random_long | 1d | 5198 | 39.9 | 0.047 | 1.08 | 51.7 | 39.9 | nan |
| pdl_sweep_reversal | 1d | 7233 | 35.9 | 0.053 | 1.08 | 86.2 | 38.0 | 34.3 |
| equal_lows_sweep | 1d | 774 | 38.0 | 0.084 | 1.13 | 43.3 | 41.9 | 34.5 |
| zone_wick_rejection | 1d | 1443 | 33.7 | -0.04 | 0.94 | 124.0 | 34.8 | 32.5 |
| fib_golden_zone | 1d | 2239 | 48.0 | -0.019 | 0.96 | 81.5 | 50.2 | 45.7 |
| breakout_retest | 1d | 3795 | 34.9 | -0.013 | 0.98 | 152.6 | 33.8 | 35.8 |
| direct_breakout | 1d | 3942 | 39.0 | 0.061 | 1.1 | 48.6 | 39.7 | 38.2 |
| engulfing | 1d | 5209 | 36.2 | 0.018 | 1.03 | 60.5 | 38.0 | 34.8 |
| engulfing_trend | 1d | 1000 | 35.9 | 0.041 | 1.06 | 57.6 | 37.9 | 34.2 |
| pin_bar | 1d | 7372 | 33.0 | -0.017 | 0.98 | 204.8 | 33.8 | 32.1 |
| pin_bar_trend | 1d | 1408 | 35.7 | 0.051 | 1.08 | 71.6 | 36.2 | 35.2 |
| star3 | 1d | 2070 | 36.9 | 0.026 | 1.04 | 53.8 | 39.2 | 34.1 |
| fvg_retest | 1d | 7134 | 33.3 | -0.076 | 0.89 | 551.8 | 34.3 | 32.4 |
| fake_breakout | 1d | 2538 | 37.7 | 0.066 | 1.1 | 59.4 | 39.7 | 36.2 |
| inside_bar_breakout | 1d | 3662 | 38.1 | 0.022 | 1.04 | 112.6 | 40.4 | 35.9 |
| weekly_200ma_touch | 1w | 89 | 40.4 | 0.044 | 1.1 | 8.7 | nan | nan |
| random_weekly | 1w | 325 | 45.8 | 0.143 | 1.37 | 12.1 | nan | nan |

## Indices (full history)

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| weekly_200ma_touch | 1w | 54 | 79.6 | 0.751 | 5.52 | 1.9 | nan | nan |

## 5m nifty50 (60d)

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| intraday_random | 5m | 9363 | 37.7 | -0.088 | 0.87 | 825.6 | nan | nan |
| intraday_pdl_sweep | 5m | 1104 | 40.9 | -0.06 | 0.9 | 79.8 | nan | nan |
| intraday_pdl_sweep_vwap | 5m | 838 | 40.7 | -0.085 | 0.84 | 86.6 | nan | nan |

## 5m indices (60d)

| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |
|---|---|---|---|---|---|---|---|---|
| intraday_random | 5m | 374 | 40.9 | -0.036 | 0.95 | 30.6 | nan | nan |
| intraday_pdl_sweep | 5m | 63 | 54.0 | 0.255 | 1.53 | 10.2 | nan | nan |
| intraday_pdl_sweep_vwap | 5m | 48 | 58.3 | 0.328 | 1.8 | 7.3 | nan | nan |
