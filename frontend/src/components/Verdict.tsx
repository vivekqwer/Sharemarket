import { useMemo, useState } from "react";
import { api, fmt, Research } from "../api";

const VERDICT_HELP: Record<string, string> = {
  BUY: "All mandatory gates pass and the evidence agrees. A setup worth acting on with the plan below.",
  WATCH: "Leaning positive but not enough agreement yet. Wait for the failing checks to turn before acting.",
  HOLD: "No edge right now — evidence is mixed or flat. Do nothing.",
  EXIT: "Clear downtrend with weak evidence. Existing holders should reassess; no new buying.",
  AVOID: "Hard blocker present (see below). Do not trade this now.",
};

function Checks({ r }: { r: Research }) {
  const icon = (s: string) => (s === "pass" ? "✓" : s === "fail" ? "✗" : "–");
  return (
    <ul className="checks">
      {r.checks.map((c) => (
        <li key={c.key} className={`chk ${c.status}`}>
          <span className="chk-ic">{icon(c.status)}</span>
          <span className="chk-lb">{c.label}{c.mandatory && <em className="must" title="Mandatory for a BUY"> ·must</em>}</span>
          <span className="chk-dt">{c.detail}</span>
        </li>
      ))}
    </ul>
  );
}

function PositionSizer({ entry, stop }: { entry: number; stop: number }) {
  const [cap, setCap] = useState(100000);
  const [riskPct, setRiskPct] = useState(1);
  const riskPer = Math.abs(entry - stop);
  const qty = riskPer > 0 ? Math.floor((cap * riskPct) / 100 / riskPer) : 0;
  const deploy = qty * entry;
  return (
    <div className="sizer">
      <h4>Position size</h4>
      <div className="sizer-in">
        <label>Capital<input type="number" value={cap} min={0} onChange={(e) => setCap(+e.target.value)} /></label>
        <label>Risk %<input type="number" value={riskPct} min={0} step={0.5} onChange={(e) => setRiskPct(+e.target.value)} /></label>
      </div>
      <dl className="kv tight">
        <dt>Risk / share</dt><dd>{fmt(riskPer)}</dd>
        <dt>Quantity</dt><dd className="strong">{qty.toLocaleString("en-IN")}</dd>
        <dt>Money at risk</dt><dd className="down">{fmt((cap * riskPct) / 100)}</dd>
        <dt>Capital deployed</dt><dd>{fmt(deploy)}</dd>
      </dl>
      <p className="tiny muted">Risk-based sizing: quantity = (capital × risk%) ÷ (entry − stop). Never risk more than 1–2% per trade.</p>
    </div>
  );
}

export default function Verdict({ ticker }: { ticker: string }) {
  const [r, setR] = useState<Research | null>(null);
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(true);

  const load = useMemo(() => (refresh = false) => {
    setBusy(true); setErr("");
    api<Research>(`/api/research/stock/${encodeURIComponent(ticker)}${refresh ? "?refresh=true" : ""}`)
      .then((d) => setR(d)).catch((e) => setErr(e.message)).finally(() => setBusy(false));
  }, [ticker]);

  // eslint-disable-next-line react-hooks/exhaustive-deps
  useMemo(() => load(), [ticker]);

  if (err) return <section className="card"><h3>Research</h3><div className="muted">Could not analyse: {err}</div></section>;
  if (!r) return <section className="card"><h3>Research</h3><div className="muted pad">Analysing every parameter…</div></section>;

  const v = r.verdict;
  const tr = r.evidence?.track_record;
  return (
    <section className={`card verdict-card v-${v.toLowerCase()}`}>
      <div className="row-between">
        <div>
          <span className={`badge big ${v.toLowerCase()}`}>{v}</span>
          <span className="conv" title="Evidence-agreement, not a probability of profit">conviction {r.conviction}/100</span>
        </div>
        <button className="btn ghost sm" disabled={busy} onClick={() => load(true)}>{busy ? "…" : "↻ Refresh"}</button>
      </div>
      <p className="headline">{r.headline}</p>
      <p className="tiny muted">{VERDICT_HELP[v]}</p>

      {!!r.blockers.length && (
        <div className="blockers"><strong>Blockers</strong>
          <ul>{r.blockers.map((b) => <li key={b}>{b}</li>)}</ul>
        </div>
      )}

      {r.plan && (v === "BUY" || v === "WATCH") && (
        <div className="plan">
          <h4>Trade plan {v === "WATCH" && <em className="muted small">(only once this turns to BUY)</em>}</h4>
          <div className="plan-grid">
            <div><span>Entry</span><b>{fmt(r.plan.entry)}</b></div>
            <div><span>Stop loss</span><b className="down">{fmt(r.plan.stop)}</b><small>{r.plan.stop_basis}</small></div>
            <div><span>Target 1</span><b className="up">{fmt(r.plan.target1)}</b><small>{r.plan.target1_basis}</small></div>
            <div><span>Target 2</span><b className="up">{fmt(r.plan.target2)}</b></div>
            <div><span>Risk : Reward</span><b>1 : {fmt(r.plan.rr, 1)}</b></div>
            <div><span>Risk</span><b>{fmt(r.plan.risk_pct, 1)}%</b><small>hold ≤ {r.plan.horizon_days}d</small></div>
          </div>
          <PositionSizer entry={r.plan.entry} stop={r.plan.stop} />
        </div>
      )}

      <h4 className="mt">Every check <span className="muted small">({r.checks_summary.pass}/{r.checks_summary.known} pass)</span></h4>
      <Checks r={r} />

      <div className="ev-grid">
        <div><span className="ev-k">Market regime</span><span className={`tag ${r.regime.score >= 0 ? "ok" : "bad"}`}>{r.regime.label}</span>
          {r.regime.vix != null && <small className="muted"> · VIX {fmt(r.regime.vix, 1)}</small>}</div>
        <div><span className="ev-k">News (90d)</span>{r.news.available
          ? <>{r.news.n} items, score {fmt(r.news.score, 2)}{r.news.red_flags.length ? <span className="tag bad"> {r.news.red_flags.length} red flag</span> : ""}</>
          : <span className="muted">none</span>}</div>
        <div><span className="ev-k">Fundamentals</span>{r.fundamentals.available
          ? <>score {fmt(r.fundamentals.score, 0)} <small className="muted">(conf {fmt(r.fundamentals.confidence, 1)})</small></>
          : <span className="muted">unavailable</span>}</div>
        <div><span className="ev-k">Earnings</span>{r.earnings_in_days != null ? `in ${r.earnings_in_days}d` : <span className="muted">n/a</span>}</div>
      </div>

      <div className="proven">
        <h4>Proven strategies used <span className="muted small">(passed backtest vs random)</span></h4>
        {r.learned.active.length ? (
          <ul className="proven-list">
            {r.learned.active.map((a) => (
              <li key={a.name}><b>{a.title}</b> — avg R {fmt(a.avg_r, 2)} over {a.trades.toLocaleString("en-IN")} trades
                <span className="tag ok">+{fmt(a.edge_r, 2)}R vs random</span>
                <div className="sub">{a.rule}</div></li>
            ))}
          </ul>
        ) : <div className="muted">No backtest-proven strategy fires on this stock right now. The verdict relies on trend, regime, news and fundamentals only.</div>}
        <p className="tiny muted">Candlestick / FVG / breakout patterns are deliberately NOT used as signals — they did not beat random in testing.</p>
      </div>

      {tr && (
        <div className="track-note">
          <span className="ev-k">Live track record</span>
          {tr.reliable
            ? <>{tr.resolved} resolved · win {fmt(tr.win_rate, 0)}% · avg R {fmt(tr.avg_r, 2)} · alpha {fmt(tr.alpha_pct, 1)}%</>
            : <span className="muted">building — {tr.resolved} resolved so far (needs 30 to judge accuracy)</span>}
        </div>
      )}

      <p className="tiny muted disc">{r.disclaimer}</p>
    </section>
  );
}
