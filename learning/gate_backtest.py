"""Does the research engine's technical BUY gate beat random long entries with the same exits?

Run: python learning/gate_backtest.py   ->  prints a table and writes the rows into data/knowledge/backtests.json
(names: technical_gate / random_long_2_3) so the dashboard shows them next to the video strategies.
"""
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data_pipeline"))
import backtest as bt          # noqa: E402
import strategies as S         # noqa: E402
import symbols                 # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SINCE = "2015-01-01"


def main():
    rows = []
    for label, key, uni, bench_t in [("NSE Nifty500", "nifty500", "nse", "IDX_NSEI"),
                                     ("US S&P500", "sp500", "sp500", "IDX_GSPC"),
                                     ("SGX STI", "sti", "sti", "IDX_STI")]:
        bench = pd.read_parquet(ROOT / "data" / "prices" / "daily" / "indices" / f"{bench_t}.parquet")["close"]
        bench.index = bench.index.tz_localize(None) if bench.index.tz is not None else bench.index
        allowed = {t.replace("^", "IDX_").replace("=", "_") for t in symbols.load(key)["yahoo"]}
        data = [(t, df[df.index >= "2013-06-01"]) for t, df in bt.load_daily(uni, list(allowed))]
        gate = S.make_trend_gate(bench)
        for name, fn in (("technical_gate", gate), ("random_long_2_3", S.random_long_2_3)):
            # signals computed with 2013 warm-up, trades counted from SINCE
            def f(df, fn=fn):
                s = fn(df)
                return s[s.index >= SINCE]
            r, t = bt.run_strategy(name, f, data, max_bars=20)
            rows.append({"market": label, "timeframe": "1d", **r.row()})
            print(f"{label:14s} {name:16s} n={r.trades:6d} win={r.win_rate}% avgR={r.avg_r} PF={r.profit_factor}", flush=True)
    p = ROOT / "data" / "knowledge" / "backtests.json"
    old = [r for r in json.loads(p.read_text(encoding="utf-8")) if r.get("name") not in ("technical_gate", "random_long_2_3")]
    p.write_text(json.dumps(old + rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
