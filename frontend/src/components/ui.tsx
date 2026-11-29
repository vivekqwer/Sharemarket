import { Link } from "react-router-dom";
import { fmt, Signal } from "../api";

export function SignalBadge({ s, strength }: { s: string; strength?: string }) {
  return <span className={`badge ${s.toLowerCase()}`}>{strength === "STRONG" ? "STRONG " : ""}{s}</span>;
}

export function Change({ v }: { v: number | null | undefined }) {
  if (v === null || v === undefined) return <span className="muted">—</span>;
  return <span className={v >= 0 ? "up" : "down"}>{v >= 0 ? "+" : ""}{fmt(v)}%</span>;
}

export function ScoreBar({ v }: { v: number }) {
  const w = Math.min(100, Math.abs(v)) / 2;
  return (
    <div className="scorebar" title={`Score ${v}`}>
      <div className={v >= 0 ? "pos" : "neg"} style={{ width: `${w}%`, [v >= 0 ? "left" : "right"]: "50%" }} />
      <span>{v > 0 ? "+" : ""}{v}</span>
    </div>
  );
}

export function MiniTable({ rows, empty = "No data" }: { rows: Signal[]; empty?: string }) {
  if (!rows?.length) return <div className="muted pad">{empty}</div>;
  return (
    <table className="tbl compact">
      <tbody>
        {rows.map((r) => (
          <tr key={r.ticker}>
            <td><Link to={`/stock/${encodeURIComponent(r.ticker)}`} className="sym">{r.symbol}</Link><div className="sub">{r.name}</div></td>
            <td className="num">{fmt(r.close)}</td>
            <td className="num"><Change v={r.change_pct} /></td>
            <td className="num"><SignalBadge s={r.signal} strength={r.strength} /></td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export function Loading() { return <div className="muted pad">Loading…</div>; }
export function ErrorBox({ msg }: { msg: string }) { return <div className="error">{msg}</div>; }
