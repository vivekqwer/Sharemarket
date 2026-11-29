import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api, fmt, Signal } from "../api";
import { Change, ErrorBox, ScoreBar, SignalBadge } from "../components/ui";

const PAGE = 50;

export default function Signals() {
  const [params, setParams] = useSearchParams();
  const market = params.get("market") || "ALL";
  const signal = params.get("signal") || "ALL";
  const q = params.get("q") || "";
  const sort = params.get("sort") || "score";
  const order = params.get("order") || "desc";
  const page = Number(params.get("page") || 0);
  const [rows, setRows] = useState<Signal[]>([]);
  const [total, setTotal] = useState(0);
  const [err, setErr] = useState("");
  const [loading, setLoading] = useState(true);

  const set = (k: string, v: string) => {
    const p = new URLSearchParams(params);
    if (v && v !== "ALL") p.set(k, v); else p.delete(k);
    if (k !== "page") p.delete("page");
    setParams(p);
  };

  useEffect(() => {
    setLoading(true);
    const qs = new URLSearchParams({ market, signal, q, sort, order, limit: String(PAGE), offset: String(page * PAGE) });
    api<{ total: number; rows: Signal[] }>(`/api/signals?${qs}`)
      .then((r) => { setRows(r.rows); setTotal(r.total); setErr(""); })
      .catch((e) => setErr(e.message)).finally(() => setLoading(false));
  }, [market, signal, q, sort, order, page]);

  const th = (key: string, label: string) => (
    <th className="num click" onClick={() => {
      const p = new URLSearchParams(params);
      p.set("sort", key);
      p.set("order", sort === key && order === "desc" ? "asc" : "desc");
      p.delete("page");
      setParams(p);
    }}>
      {label}{sort === key ? (order === "desc" ? " ▼" : " ▲") : ""}
    </th>
  );

  return (
    <>
      <div className="page-head"><h1>Signals</h1><span className="muted small">{total} stocks</span></div>
      <div className="filters">
        <select value={market} onChange={(e) => set("market", e.target.value)}>
          <option value="ALL">All markets</option><option value="NSE">India (NSE)</option><option value="US">US</option><option value="SGX">Singapore</option>
        </select>
        <select value={signal} onChange={(e) => set("signal", e.target.value)}>
          <option value="ALL">All signals</option><option value="BUY">BUY</option><option value="SELL">SELL</option><option value="HOLD">HOLD</option>
        </select>
        <input placeholder="Filter by name/symbol" defaultValue={q} onKeyDown={(e) => e.key === "Enter" && set("q", (e.target as HTMLInputElement).value)} />
      </div>
      {err && <ErrorBox msg={err} />}
      <div className="card flush scroll-x">
        <table className="tbl">
          <thead>
            <tr>
              <th>Stock</th>{th("close", "Price")}{th("change_pct", "Chg %")}<th>Signal</th>{th("score", "Score")}
              <th className="num">Entry</th><th className="num">Stop loss</th><th className="num">Target</th>
              {th("hit_rate", "Hit rate")}{th("rsi", "RSI")}{th("vol_ratio", "Vol x")}
            </tr>
          </thead>
          <tbody className={loading ? "dim" : ""}>
            {rows.map((r) => (
              <tr key={r.ticker}>
                <td><Link to={`/stock/${encodeURIComponent(r.ticker)}`} className="sym">{r.symbol}</Link><div className="sub">{r.name} · {r.market}</div></td>
                <td className="num">{fmt(r.close)}</td>
                <td className="num"><Change v={r.change_pct} /></td>
                <td><SignalBadge s={r.signal} strength={r.strength} /></td>
                <td className="num"><ScoreBar v={r.score} /></td>
                <td className="num">{r.signal !== "HOLD" ? fmt(r.entry) : "—"}</td>
                <td className="num down">{fmt(r.stop_loss)}</td>
                <td className="num up">{fmt(r.target)}</td>
                <td className="num" title={r.hit_samples ? `${r.hit_samples} past signals, judged 10 trading days later` : ""}>
                  {r.hit_rate != null ? `${fmt(r.hit_rate, 1)}%` : "—"}
                </td>
                <td className="num">{fmt(r.rsi, 0)}</td>
                <td className="num">{fmt(r.vol_ratio, 1)}</td>
              </tr>
            ))}
            {!rows.length && !loading && <tr><td colSpan={11} className="muted pad">No matches</td></tr>}
          </tbody>
        </table>
      </div>
      <div className="pager">
        <button className="btn ghost sm" disabled={page === 0} onClick={() => set("page", String(page - 1))}>← Prev</button>
        <span className="muted small">Page {page + 1} / {Math.max(1, Math.ceil(total / PAGE))}</span>
        <button className="btn ghost sm" disabled={(page + 1) * PAGE >= total} onClick={() => set("page", String(page + 1))}>Next →</button>
      </div>
      <p className="muted small">Hit rate = how often this stock's same signal was correct 10 trading days later over the past ~3 years.</p>
    </>
  );
}
