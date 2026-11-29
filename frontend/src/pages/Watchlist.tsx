import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api, fmt, Signal } from "../api";
import { Change, Loading, ScoreBar, SignalBadge } from "../components/ui";

export default function Watchlist() {
  const [rows, setRows] = useState<Signal[] | null>(null);
  const load = () => api<Signal[]>("/api/watchlist").then(setRows);
  useEffect(() => { load(); }, []);

  const remove = async (t: string) => { await api(`/api/watchlist/${encodeURIComponent(t)}`, { method: "DELETE" }); load(); };

  if (!rows) return <Loading />;
  return (
    <>
      <div className="page-head"><h1>Watchlist</h1></div>
      {!rows.length ? (
        <div className="card muted">Your watchlist is empty. Open any stock and click ☆ Watch.</div>
      ) : (
        <div className="card flush scroll-x">
          <table className="tbl">
            <thead><tr><th>Stock</th><th className="num">Price</th><th className="num">Chg %</th><th>Signal</th><th className="num">Score</th><th className="num">Hit rate</th><th /></tr></thead>
            <tbody>
              {rows.map((r) => (
                <tr key={r.ticker}>
                  <td><Link to={`/stock/${encodeURIComponent(r.ticker)}`} className="sym">{r.symbol}</Link><div className="sub">{r.name}</div></td>
                  <td className="num">{fmt(r.close)}</td>
                  <td className="num"><Change v={r.change_pct} /></td>
                  <td><SignalBadge s={r.signal} /></td>
                  <td className="num"><ScoreBar v={r.score} /></td>
                  <td className="num">{r.hit_rate != null ? `${fmt(r.hit_rate, 1)}%` : "—"}</td>
                  <td className="num"><button className="btn ghost sm" onClick={() => remove(r.ticker)}>Remove</button></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  );
}
