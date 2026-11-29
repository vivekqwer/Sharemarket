"""Forward-test ledger: every BUY the engine issues is stored with entry/stop/target and judged later on real prices.

This is the only honest measure of recommendation accuracy: news and fundamentals cannot be backtested
(no point-in-time data), so the system earns trust from its own resolved track record.
Rules: entry at next open after the recommendation; stop checked before target inside a bar; gaps fill at the open;
20-trading-day horizon; 0.1% round-trip cost; benchmark return recorded for comparison.
"""
import json
import sqlite3
from datetime import datetime, timezone

import pandas as pd

from .common import DATA, MARKETS, load_daily

DB = DATA / "ledger.db"
COST_PCT = 0.10
MIN_SAMPLES = 30


def _con() -> sqlite3.Connection:
    con = sqlite3.connect(DB, timeout=30)
    con.row_factory = sqlite3.Row
    con.executescript("""
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ticker TEXT, name TEXT, market TEXT,
            created TEXT, asof TEXT, verdict TEXT, conviction INTEGER, comb REAL,
            entry REAL, stop REAL, target REAL, horizon_days INTEGER,
            status TEXT DEFAULT 'OPEN', entry_fill REAL, exit_price REAL, exit_date TEXT,
            r REAL, ret_pct REAL, bench_ret_pct REAL, report TEXT);
        CREATE INDEX IF NOT EXISTS idx_rec_ticker ON recommendations(ticker, status);""")
    return con


def record(report: dict) -> int | None:
    """Store a BUY. Skips duplicates (open position, or any recommendation in the last 5 days)."""
    if report.get("verdict") != "BUY" or not report.get("plan"):
        return None
    p = report["plan"]
    con = _con()
    try:
        t = report["ticker"]
        if con.execute("SELECT 1 FROM recommendations WHERE ticker=? AND (status='OPEN' OR created>?)",
                       (t, (datetime.now(timezone.utc) - pd.Timedelta(days=5)).isoformat())).fetchone():
            return None
        cur = con.execute(
            "INSERT INTO recommendations (ticker,name,market,created,asof,verdict,conviction,comb,entry,stop,target,horizon_days,report)"
            " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (t, report.get("name"), report.get("market"), datetime.now(timezone.utc).isoformat(), report["asof"],
             "BUY", report["conviction"], report["scores"]["combined"], p["entry"], p["stop"], p["target1"],
             p.get("horizon_days", 20), json.dumps({k: report[k] for k in ("headline", "checks", "scores")}, default=str)))
        con.commit()
        return cur.lastrowid
    finally:
        con.close()


def resolve_open() -> dict:
    con = _con()
    done = still = 0
    try:
        for r in con.execute("SELECT * FROM recommendations WHERE status='OPEN'").fetchall():
            df = load_daily(r["ticker"])
            if df is None:
                continue
            fut = df[df.index > pd.Timestamp(r["asof"])]
            if fut.empty:
                still += 1
                continue
            entry = float(fut.open.iloc[0])
            stop, tgt, hz = r["stop"], r["target"], int(r["horizon_days"])
            exit_p = exit_d = None
            status = "OPEN"
            for j in range(min(len(fut), hz)):
                o, hi, lo, c = (float(fut[k].iloc[j]) for k in ("open", "high", "low", "close"))
                if lo <= stop or o <= stop:
                    exit_p, status = (o if o <= stop else stop), "LOSS"
                elif hi >= tgt or o >= tgt:
                    exit_p, status = (o if o >= tgt else tgt), "WIN"
                if exit_p is not None:
                    exit_d = fut.index[j]
                    break
            if exit_p is None and len(fut) >= hz:
                exit_p, exit_d, status = float(fut.close.iloc[hz - 1]), fut.index[hz - 1], "EXPIRED"
            if exit_p is None:
                still += 1
                continue
            risk = entry - stop
            net = (exit_p - entry) - entry * COST_PCT / 100
            rr = net / risk if risk > 0 else None
            ret = net / entry * 100
            bench = load_daily(MARKETS[r["market"]]["bench"]) if r["market"] in MARKETS else None
            bret = None
            if bench is not None:
                b0 = bench.close[bench.index <= pd.Timestamp(r["asof"])]
                b1 = bench.close[bench.index <= exit_d]
                if len(b0) and len(b1):
                    bret = float(b1.iloc[-1] / b0.iloc[-1] - 1) * 100
            con.execute("UPDATE recommendations SET status=?, entry_fill=?, exit_price=?, exit_date=?, r=?, ret_pct=?, bench_ret_pct=? WHERE id=?",
                        (status, entry, exit_p, exit_d.strftime("%Y-%m-%d"), rr, ret, bret, r["id"]))
            done += 1
        con.commit()
    finally:
        con.close()
    return {"resolved": done, "still_open": still}


def track_record() -> dict:
    con = _con()
    try:
        rows = [dict(r) for r in con.execute("SELECT * FROM recommendations ORDER BY created DESC").fetchall()]
    finally:
        con.close()
    for r in rows:
        r.pop("report", None)
    res = [r for r in rows if r["status"] != "OPEN" and r["r"] is not None]
    opn = [r for r in rows if r["status"] == "OPEN"]
    out = {"total": len(rows), "open": len(opn), "resolved": len(res), "min_samples": MIN_SAMPLES,
           "reliable": len(res) >= MIN_SAMPLES, "open_positions": opn[:50], "recent": res[:25]}
    if res:
        wins = [r for r in res if r["r"] > 0]
        out.update({
            "win_rate": round(len(wins) / len(res) * 100, 1),
            "avg_r": round(sum(r["r"] for r in res) / len(res), 3),
            "avg_ret_pct": round(sum(r["ret_pct"] for r in res) / len(res), 2),
            "avg_bench_pct": round(sum((r["bench_ret_pct"] or 0) for r in res) / len(res), 2),
        })
        out["alpha_pct"] = round(out["avg_ret_pct"] - out["avg_bench_pct"], 2)
        buckets = {"<45": [], "45-60": [], "60+": []}
        for r in res:
            buckets["<45" if r["conviction"] < 45 else "45-60" if r["conviction"] < 60 else "60+"].append(r)
        out["by_conviction"] = {k: {"n": len(v), "win_rate": round(sum(1 for x in v if x["r"] > 0) / len(v) * 100, 1),
                                    "avg_r": round(sum(x["r"] for x in v) / len(v), 3)} for k, v in buckets.items() if v}
    return out
