import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { api, fmt, NewsItem, Signal, timeAgo } from "../api";
import PriceChart, { Candle } from "../components/PriceChart";
import Verdict from "../components/Verdict";
import { Change, ErrorBox, Loading, ScoreBar, SignalBadge } from "../components/ui";

type Detail = { info: Signal; candles: Candle[]; news: NewsItem[] };
const RANGES: [string, number][] = [["3M", 66], ["6M", 130], ["1Y", 252], ["3Y", 756], ["5Y", 1260], ["Max", 10000]];

export default function Stock() {
  const { ticker = "" } = useParams();
  const [days, setDays] = useState(252);
  const [d, setD] = useState<Detail | null>(null);
  const [err, setErr] = useState("");
  const [watched, setWatched] = useState(false);

  useEffect(() => {
    setErr("");
    api<Detail>(`/api/stock/${encodeURIComponent(ticker)}?days=${days}`).then(setD).catch((e) => setErr(e.message));
  }, [ticker, days]);
  useEffect(() => {
    api<Signal[]>("/api/watchlist").then((w) => setWatched(w.some((x) => x.ticker === ticker))).catch(() => {});
  }, [ticker]);

  const toggleWatch = async () => {
    await api(`/api/watchlist/${encodeURIComponent(ticker)}`, { method: watched ? "DELETE" : "POST" });
    setWatched(!watched);
  };

  if (err) return <ErrorBox msg={err} />;
  if (!d) return <Loading />;
  const i = d.info;
  const rr = i.stop_loss && i.target && i.entry ? Math.abs(i.target - i.entry) / Math.abs(i.entry - i.stop_loss) : null;

  return (
    <>
      <div className="page-head stock-head">
        <div>
          <h1>{i.symbol || ticker} <span className="muted small">{i.market}</span></h1>
          <div className="muted">{i.name}{i.industry ? ` · ${i.industry}` : ""}</div>
        </div>
        <div className="price-big">
          {fmt(i.close)} <Change v={i.change_pct} />
          <div className="muted small">Close {i.date}</div>
        </div>
        <button className="btn ghost sm" onClick={toggleWatch}>{watched ? "★ Watching" : "☆ Watch"}</button>
      </div>

      <Verdict ticker={ticker} />

      <div className="grid-stock">
        <section className="card">
          <div className="tabs small-tabs">
            {RANGES.map(([l, n]) => <button key={l} className={days === n ? "active" : ""} onClick={() => setDays(n)}>{l}</button>)}
          </div>
          <PriceChart candles={d.candles} levels={i} />
        </section>

        <aside className="stack">
          <section className="card signal-card">
            <div className="row-between"><h3>Signal</h3><SignalBadge s={i.signal || "HOLD"} strength={i.strength} /></div>
            {i.score !== undefined && <ScoreBar v={i.score} />}
            <dl className="kv">
              <dt>Entry</dt><dd>{i.signal !== "HOLD" ? fmt(i.entry) : "—"}</dd>
              <dt>Stop loss</dt><dd className="down">{fmt(i.stop_loss)}</dd>
              <dt>Target</dt><dd className="up">{fmt(i.target)}</dd>
              <dt>Risk : Reward</dt><dd>{rr ? `1 : ${fmt(rr, 1)}` : "—"}</dd>
              <dt>Hit rate (10d)</dt><dd>{i.hit_rate != null ? `${fmt(i.hit_rate, 1)}% of ${i.hit_samples}` : "—"}</dd>
            </dl>
            {!!i.reasons?.length && <ul className="reasons">{i.reasons.map((r) => <li key={r}>{r}</li>)}</ul>}
          </section>
          <section className="card">
            <h3>Indicators</h3>
            <dl className="kv">
              <dt>RSI 14</dt><dd>{fmt(i.rsi, 1)}</dd>
              <dt>MACD hist</dt><dd>{fmt(i.macd_hist)}</dd>
              <dt>SMA 50</dt><dd>{fmt(i.sma50)}</dd>
              <dt>SMA 200</dt><dd>{fmt(i.sma200)}</dd>
              <dt>ATR 14</dt><dd>{fmt(i.atr)}</dd>
              <dt>Volume vs 20d</dt><dd>{fmt(i.vol_ratio, 1)}x</dd>
              <dt>52w high</dt><dd>{fmt(i.high52)}</dd>
              <dt>52w low</dt><dd>{fmt(i.low52)}</dd>
            </dl>
          </section>
        </aside>
      </div>

      <section className="card">
        <h3>Related news</h3>
        {d.news.length ? (
          <ul className="news-list">
            {d.news.map((n) => (
              <li key={n.link}><a href={n.link} target="_blank" rel="noreferrer">{n.title}</a>
                <div className="sub">{n.source} · {timeAgo(n.published)}</div></li>
            ))}
          </ul>
        ) : <div className="muted">No recent news mentioning this stock.</div>}
      </section>
    </>
  );
}
