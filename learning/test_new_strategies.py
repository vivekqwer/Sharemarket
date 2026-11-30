"""Quick honest test of the newly-coded candlestick/structure strategies vs the random baseline,
across NSE Nifty500, US S&P500, SGX STI daily. Prints a verdict per market. Does not touch backtests.json."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data_pipeline"))
import backtest as bt          # noqa: E402
import strategies as S         # noqa: E402
import symbols                 # noqa: E402

SINCE = "2015-01-01"
NEW = ["engulfing", "engulfing_trend", "pin_bar", "pin_bar_trend", "star3",
       "fvg_retest", "fake_breakout", "inside_bar_breakout"]


def main():
    for label, key, uni in [("NSE Nifty500", "nifty500", "nse"),
                            ("US S&P500", "sp500", "sp500"),
                            ("SGX STI", "sti", "sti")]:
        allowed = {t.replace("^", "IDX_").replace("=", "_") for t in symbols.load(key)["yahoo"]}
        data = [(t, df[df.index >= SINCE]) for t, df in bt.load_daily(uni, list(allowed))]
        print(f"\n=== {label}  ({len(data)} tickers) ===", flush=True)
        base, _ = bt.run_strategy("random_baseline", S.random_baseline, data, max_bars=20)
        print(f"  {'random_baseline':20s} n={base.trades:6d} win={base.win_rate}% avgR={base.avg_r} PF={base.profit_factor}  <-- benchmark", flush=True)
        for s in NEW:
            r, _ = bt.run_strategy(s, S.DAILY[s], data, max_bars=20)
            edge = round(r.avg_r - base.avg_r, 3) if r.avg_r == r.avg_r else None
            verdict = "BEATS random" if (edge is not None and edge > 0.03 and r.trades > 300) else "~random / worse"
            print(f"  {s:20s} n={r.trades:6d} win={r.win_rate}% avgR={r.avg_r} PF={r.profit_factor}  edge={edge}  {verdict}", flush=True)


if __name__ == "__main__":
    main()
