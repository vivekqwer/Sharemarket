import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api, fmt, Position, TrackRecord as TR } from "../api";
import { ErrorBox, Loading } from "../components/ui";

function Stat({ label, value, sub }: { label: string; value: string; sub?: string }) {
  return <div className="stat"><div className="stat-v">{value}</div><div className="stat-l">{label}</div>{sub && <div className="tiny muted">{sub}</div>}</div>;
}

function Row({ p }: { p: Position }) {
  const r = p.r;
  return (
    <tr>
      <td><Link to={`/stock/${encodeURIComponent(p.ticker)}`} className="sym">{p.ticker.replace(/\.(NS|SI)$/, "")}</Link>
        <div className="sub">{p.verdict} · conv {p.conviction}</div></td>
      <td className="num">{fmt(p.entry)}</td>
      <td className="num down">{fmt(p.stop)}</td>
      <td className="num up">{fmt(p.target)}</td>
      <td className="num">{p.status === "OPEN" ? <span className="muted">open</span> : <span className={r != null && r >= 0 ? "up" : "down"}>{r != null ? `${r >= 0 ? "+" : ""}${fmt(r, 2)}R` : "—"}</span>}</td>
      <td className="num">{p.ret_pct != null ? <span className={p.ret_pct >= 0 ? "up" : "down"}>{p.ret_pct >= 0 ? "+" : ""}{fmt(p.ret_pct, 1)}%</span> : "—"}</td>
      <td className="muted small">{p.asof}</td>
    </tr>
  );
}

export default function TrackRecord() {
  const [d, setD] = useState<TR | null>(null);
  const [err, setErr] = useState("");
  useEffect(() => { api<TR>("/api/research/track-record").then(setD).catch((e) => setErr(e.message)); }, []);
  if (err) return <ErrorBox msg={err} />;
  if (!d) return <Loading />;

  const rows = [...(d.recent || []), ...(d.open_positions || [])];
  return (
    <>
      <div className="page-head"><h1>Track record</h1>
        <div className="muted small">Every BUY the engine issues is logged and followed to its stop or target. This — not conviction — is the honest accuracy measure.</div>
      </div>
      <div className="stats-row">
        <Stat label="Signals logged" value={`${d.total}`} />
        <Stat label="Resolved" value={`${d.resolved}`} sub={`of ${d.min_samples} needed`} />
        <Stat label="Win rate" value={d.reliable ? `${fmt(d.win_rate, 0)}%` : "—"} />
        <Stat label="Avg R" value={d.reliable ? fmt(d.avg_r, 2) : "—"} />
        <Stat label="Alpha vs index" value={d.reliable ? `${fmt(d.alpha_pct, 1)}%` : "—"} />
      </div>
      {!d.reliable && <div className="note">Not enough resolved trades yet to judge accuracy ({d.resolved}/{d.min_samples}). Numbers appear once {d.min_samples} signals have hit their stop or target.</div>}
      <section className="card">
        <table className="tbl">
          <thead><tr><th>Stock</th><th className="num">Entry</th><th className="num">Stop</th><th className="num">Target</th><th className="num">Result</th><th className="num">Return</th><th>As of</th></tr></thead>
          <tbody>{rows.length ? rows.map((p) => <Row key={p.id} p={p} />) : <tr><td colSpan={7} className="muted pad">No positions logged yet.</td></tr>}</tbody>
        </table>
      </section>
    </>
  );
}
