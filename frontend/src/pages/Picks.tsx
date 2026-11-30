import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api, fmt, Picks as PicksT, Pick, timeAgo } from "../api";
import { Change, ErrorBox, Loading } from "../components/ui";

const ORDER = ["BUY", "WATCH", "EXIT", "AVOID", "HOLD"];

function PickCard({ p }: { p: Pick }) {
  return (
    <Link to={`/stock/${encodeURIComponent(p.ticker)}`} className={`pick v-${p.verdict.toLowerCase()}`}>
      <div className="row-between">
        <div><b className="sym">{p.symbol}</b> <span className="muted small">{p.market}</span></div>
        <span className={`badge ${p.verdict.toLowerCase()}`}>{p.verdict}</span>
      </div>
      <div className="muted small ellip">{p.name}</div>
      <div className="row-between mt-s">
        <span>{fmt(p.close)} <Change v={p.change_pct} /></span>
        <span className="muted small">conv {p.conviction} · {p.checks_summary.pass}/{p.checks_summary.known}</span>
      </div>
      {p.plan && (p.verdict === "BUY" || p.verdict === "WATCH") && (
        <div className="pick-plan">E {fmt(p.plan.entry)} · SL {fmt(p.plan.stop)} · T {fmt(p.plan.target1)} · 1:{fmt(p.plan.rr, 1)}</div>
      )}
      {!!p.blockers.length && <div className="pick-block">{p.blockers[0]}</div>}
    </Link>
  );
}

export default function Picks() {
  const [d, setD] = useState<PicksT | null>(null);
  const [err, setErr] = useState("");
  const [tab, setTab] = useState("BUY");

  useEffect(() => { api<PicksT>("/api/research/picks").then(setD).catch((e) => setErr(e.message)); }, []);
  if (err) return <ErrorBox msg={err} />;
  if (!d) return <Loading />;

  const items = d.items.filter((p) => p.verdict === tab);
  const tabs = ORDER.filter((v) => (d.counts[v] || 0) > 0);
  return (
    <>
      <div className="page-head">
        <h1>Today's picks</h1>
        <div className="muted small">Scanned {d.items.length} stocks · {d.generated ? timeAgo(d.generated) : "—"}. Gated verdicts: only BUY is a setup to act on.</div>
      </div>
      <div className="tabs">
        {tabs.map((v) => <button key={v} className={tab === v ? "active" : ""} onClick={() => setTab(v)}>{v} <span className="pill">{d.counts[v]}</span></button>)}
      </div>
      {items.length ? <div className="pick-grid">{items.map((p) => <PickCard key={p.ticker} p={p} />)}</div>
        : <div className="muted pad">No {tab} stocks right now.</div>}
      <p className="tiny muted mt">A BUY means every mandatory gate passed and the evidence agreed — not a guarantee. Most stocks never get a BUY; that selectivity is the point. Judge the system by the Track record page.</p>
    </>
  );
}
