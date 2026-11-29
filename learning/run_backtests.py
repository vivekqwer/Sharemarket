"""Backtest every codified strategy family; write knowledge/backtests.md and data/knowledge/backtests.json."""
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


def load_universe(name, key, universe):
    allowed = set(symbols.load(key)["yahoo"])
    safe = {t.replace("^", "IDX_").replace("=", "_") for t in allowed}
    data = [(t, df[df.index >= SINCE]) for t, df in bt.load_daily(universe, list(safe))]
    print(f"{name}: {len(data)} tickers", flush=True)
    return data


def side_split(trades):
    out = {}
    for side, lbl in ((1, "long"), (-1, "short")):
        t = trades[trades["side"] == side] if not trades.empty else trades
        r = bt.summarize(lbl, t)
        out[lbl] = {"trades": r.trades, "win_rate": r.win_rate, "avg_r": r.avg_r}
    return out


def main():
    results = []
    universes = [("NSE Nifty500", "nifty500", "nse"), ("US S&P500", "sp500", "sp500"), ("SGX STI", "sti", "sti")]
    if "--weekly-baseline" in sys.argv:
        # add matched random baselines for weekly_200ma_touch to the existing results (no full rerun)
        p = ROOT / "data" / "knowledge" / "backtests.json"
        old = [r for r in json.loads(p.read_text(encoding="utf-8")) if r.get("name") != "random_weekly"]
        for name, key, uni in universes:
            data = load_universe(name, key, uni)
            r, _ = bt.run_strategy("random_weekly", S.random_weekly, data, max_bars=260)
            old.append({"market": name, "timeframe": "1w", **r.row()})
            print(f"  random_weekly {name}: n={r.trades} win={r.win_rate}% avgR={r.avg_r}", flush=True)
        p.write_text(json.dumps(old, indent=1), encoding="utf-8")
        df = pd.DataFrame(old)
        write_md(df)
        return
    if "--intraday-only" in sys.argv:
        old = json.loads((ROOT / "data" / "knowledge" / "backtests.json").read_text(encoding="utf-8"))
        results = [r for r in old if r.get("timeframe") != "5m"]
        universes = []
    for name, key, uni in universes:
        data = load_universe(name, key, uni)
        for sname, fn in S.DAILY.items():
            r, trades = bt.run_strategy(sname, fn, data, max_bars=20)
            row = {"market": name, "timeframe": "1d", **r.row(), **{f"{k}_{m}": v for k, d in side_split(trades).items() for m, v in d.items()}}
            results.append(row)
            print(f"  {sname:22s} n={r.trades:6d} win={r.win_rate}% avgR={r.avg_r} PF={r.profit_factor}", flush=True)
        # long-term weekly MA (indices + stocks), hold up to 52 weeks
        r, _ = bt.run_strategy("weekly_200ma_touch", S.weekly_200ma_touch, data, max_bars=260)
        results.append({"market": name, "timeframe": "1w", **r.row()})
        print(f"  weekly_200ma_touch     n={r.trades} win={r.win_rate}% avgR={r.avg_r}", flush=True)
        rb, _ = bt.run_strategy("random_weekly", S.random_weekly, data, max_bars=260)   # matched baseline
        results.append({"market": name, "timeframe": "1w", **rb.row()})

    if universes:
        idx = [(t, df) for t, df in bt.load_daily("indices", ["IDX_NSEI", "IDX_NSEBANK", "IDX_BSESN", "IDX_GSPC", "IDX_STI"], min_rows=1000)]
        r, _ = bt.run_strategy("weekly_200ma_touch", S.weekly_200ma_touch, idx, max_bars=260)
        results.append({"market": "Indices (full history)", "timeframe": "1w", **r.row()})

    # Indian instruments only: load_intraday converts to IST, which is wrong for US indices / gold / FX
    # (their sessions would be cut at IST midnight). The old "indices" row mixed them and is superseded.
    IN_IDX = {"IDX_NSEI", "IDX_NSEBANK", "IDX_BSESN", "IDX_CNXIT"}
    for uni in ("nifty50", "indices"):
        data = [(t, d) for t, d in bt.load_intraday("5m", uni) if uni != "indices" or t in IN_IDX]
        print(f"intraday 5m {uni}: {len(data)} instruments", flush=True)
        for sname, fn in S.INTRADAY.items():
            r, trades = bt.run_strategy(sname, fn, data, max_bars=75, intraday=True)
            results.append({"market": f"5m {uni} (60d)", "timeframe": "5m", **r.row()})
            print(f"  {sname:26s} n={r.trades:5d} win={r.win_rate}% avgR={r.avg_r} PF={r.profit_factor}", flush=True)

    df = pd.DataFrame(results)
    (ROOT / "data" / "knowledge").mkdir(parents=True, exist_ok=True)
    df.to_json(ROOT / "data" / "knowledge" / "backtests.json", orient="records", indent=1)
    (ROOT / "data" / "knowledge" / "strategy_meta.json").write_text(json.dumps(S.META, indent=1), encoding="utf-8")
    write_md(df)


def write_md(df):
    lines = ["# Backtest Results", "",
             f"Daily tests since {SINCE} on current index members (survivorship bias: results look better than reality).",
             "Entry next bar open, stop first if both hit, 0.05% round-trip cost, max 20 bars (daily) / same session (5m).",
             "**A strategy passes only if avg R beats the random baseline of the same market by a clear margin with enough trades.**", ""]
    for mkt, g in df.groupby("market", sort=False):
        lines += [f"## {mkt}", "", "| Strategy | TF | Trades | Win % | Avg R | PF | Max DD (R) | Long win % | Short win % |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for _, r in g.iterrows():
            lines.append(f"| {r['name']} | {r['timeframe']} | {r['trades']} | {r['win_rate']} | {r['avg_r']} | {r['profit_factor']} | "
                         f"{r['max_dd_r']} | {r.get('long_win_rate', '')} | {r.get('short_win_rate', '')} |")
        lines.append("")
    (ROOT / "knowledge" / "backtests.md").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
