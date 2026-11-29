import { useEffect, useState } from "react";
import { api, fmt } from "../api";
import { ErrorBox, Loading } from "../components/ui";

type Channel = { channel: string; videos: number; shorts: number; hours: number; audio: number; visual: number; learned: number };
type Bt = { market: string; name: string; timeframe: string; trades: number; win_rate: number; avg_r: number; profit_factor: number; max_dd_r: number };
type Card = { name: string; title: string; rule: string; sources: { id: string; title: string; url: string }[]; backtests: Bt[] };
type Strat = { cards: Card[]; baselines: Bt[]; extracted_total: number; extracted_testable: number };
type Item = { text: string; video: string; title: string };
type Principles = { risk_management?: Item[]; psychology?: Item[]; system_ideas?: Item[] };
type Vid = { id: string; title: string; type: string; usefulness: number; summary: string; strategies: number; method: string; url: string };

const TABS = ["Coverage", "Strategies", "Principles", "Videos"] as const;

function Pct({ a, b }: { a: number; b: number }) {
  const p = b ? (a / b) * 100 : 0;
  return (
    <div className="pct"><div style={{ width: `${p}%` }} /><span>{a} / {b} ({fmt(p, 0)}%)</span></div>
  );
}

// Compared against the BEST random baseline of the same market (random both-sides and random long-only),
// because in a rising market even random long entries earn money.
function verdict(bt: Bt, baseAvg?: number) {
  if (baseAvg === undefined || bt.trades < 200) return { t: "Low sample", c: "hold" };
  const edge = bt.avg_r - baseAvg;
  if (edge > 0.05 && bt.avg_r > 0.05) return { t: `Beats random +${fmt(edge, 2)}R`, c: "buy" };
  if (edge > 0 && bt.avg_r > 0) return { t: "Marginal, not proven", c: "hold" };
  return { t: "No edge", c: "sell" };
}

export default function Knowledge() {
  const [tab, setTab] = useState<(typeof TABS)[number]>("Coverage");
  const [cov, setCov] = useState<Channel[] | null>(null);
  const [st, setSt] = useState<Strat | null>(null);
  const [pr, setPr] = useState<Principles | null>(null);
  const [vids, setVids] = useState<Vid[] | null>(null);
  const [err, setErr] = useState("");

  useEffect(() => {
    api<{ channels: Channel[] }>("/api/knowledge/coverage").then((r) => setCov(r.channels)).catch((e) => setErr(e.message));
    api<Strat>("/api/knowledge/strategies").then(setSt).catch(() => {});
    api<Principles>("/api/knowledge/principles").then(setPr).catch(() => {});
    api<Vid[]>("/api/knowledge/videos").then(setVids).catch(() => {});
  }, []);

  const tot = cov?.reduce((a, c) => ({ v: a.v + c.videos, au: a.au + c.audio, vi: a.vi + c.visual, l: a.l + c.learned }), { v: 0, au: 0, vi: 0, l: 0 });

  return (
    <>
      <div className="page-head"><h1>Knowledge</h1><span className="muted small">What the system learned from the YouTube channels</span></div>
      <div className="tabs">{TABS.map((t) => <button key={t} className={tab === t ? "active" : ""} onClick={() => setTab(t)}>{t}</button>)}</div>
      {err && <ErrorBox msg={err} />}

      {tab === "Coverage" && (!cov ? <Loading /> : (
        <section className="card flush scroll-x">
          <table className="tbl">
            <thead><tr><th>Channel</th><th className="num">Videos</th><th className="num">Hours</th><th>Audio heard</th><th>Video watched</th><th>Learned</th></tr></thead>
            <tbody>
              {cov.map((c) => (
                <tr key={c.channel}>
                  <td><a href={`https://www.youtube.com/@${c.channel}`} target="_blank" rel="noreferrer" className="sym">@{c.channel}</a><div className="sub">{c.shorts} shorts</div></td>
                  <td className="num">{c.videos}</td><td className="num">{c.hours}</td>
                  <td><Pct a={c.audio} b={c.videos} /></td><td><Pct a={c.visual} b={c.videos} /></td><td><Pct a={c.learned} b={c.videos} /></td>
                </tr>
              ))}
              {tot && <tr><td><b>Total</b></td><td className="num"><b>{tot.v}</b></td><td /><td><Pct a={tot.au} b={tot.v} /></td><td><Pct a={tot.vi} b={tot.v} /></td><td><Pct a={tot.l} b={tot.v} /></td></tr>}
            </tbody>
          </table>
          <p className="muted small pad">Audio = captions or local speech-to-text. Video = frames extracted. Learned = watched + heard + strategies extracted into the knowledge base.</p>
        </section>
      ))}

      {tab === "Strategies" && (!st ? <Loading /> : (
        <>
          <p className="muted small">{st.extracted_total} strategy rules extracted ({st.extracted_testable} testable), grouped into the families below and backtested. A family is only trusted when it beats the random baseline of the same market.</p>
          {st.cards.map((c) => (
            <section key={c.name} className="card">
              <h3 style={{ textTransform: "none", color: "var(--text)", fontSize: 16 }}>{c.title}</h3>
              <p className="muted">{c.rule}</p>
              {!!c.backtests.length && (
                <div className="scroll-x">
                  <table className="tbl compact">
                    <thead><tr><th>Market</th><th className="num">Trades</th><th className="num">Win %</th><th className="num">Avg R</th><th className="num">PF</th><th>Verdict</th></tr></thead>
                    <tbody>
                      {c.backtests.map((b) => {
                        const pool = st.baselines.filter((x) => x.market === b.market && (b.timeframe === "5m" ? x.name === "intraday_random" : b.timeframe === "1w" ? x.name === "random_weekly" : x.name === "random_baseline" || x.name === "random_long"));
                        const baseAvg = pool.length ? Math.max(...pool.map((x) => x.avg_r)) : undefined;
                        const v = verdict(b, baseAvg);
                        return (
                          <tr key={b.market}><td>{b.market}</td><td className="num">{b.trades}</td><td className="num">{fmt(b.win_rate, 1)}</td>
                            <td className="num">{fmt(b.avg_r, 3)}</td><td className="num">{fmt(b.profit_factor, 2)}</td><td><span className={`badge ${v.c}`}>{v.t}</span></td></tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}
              {!!c.sources.length && (
                <div className="small muted" style={{ marginTop: 8 }}>
                  Sources: {c.sources.map((s, i) => <span key={s.id}>{i ? " · " : ""}<a href={s.url} target="_blank" rel="noreferrer">{s.title}</a></span>)}
                </div>
              )}
            </section>
          ))}
        </>
      ))}

      {tab === "Principles" && (!pr ? <Loading /> : (
        <div className="grid2">
          {([["risk_management", "Risk management"], ["psychology", "Psychology & discipline"], ["system_ideas", "Platform ideas"]] as const).map(([k, label]) => (
            <section key={k} className="card">
              <h3>{label} ({pr[k]?.length ?? 0})</h3>
              <ul className="reasons">{(pr[k] || []).map((x, i) => <li key={i} title={x.title}>{x.text}</li>)}</ul>
            </section>
          ))}
        </div>
      ))}

      {tab === "Videos" && (!vids ? <Loading /> : (
        <section className="card flush scroll-x">
          <table className="tbl">
            <thead><tr><th>Video</th><th>Type</th><th className="num">Useful</th><th className="num">Rules</th><th>Method</th></tr></thead>
            <tbody>
              {vids.map((v) => (
                <tr key={v.id}>
                  <td style={{ whiteSpace: "normal", maxWidth: 520 }}><a href={v.url} target="_blank" rel="noreferrer" className="sym">{v.title}</a><div className="sub" style={{ maxWidth: 520, whiteSpace: "normal" }}>{v.summary}</div></td>
                  <td>{v.type}</td><td className="num">{v.usefulness}/5</td><td className="num">{v.strategies}</td><td className="small muted">{v.method}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      ))}
    </>
  );
}
