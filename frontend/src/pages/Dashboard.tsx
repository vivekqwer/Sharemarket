import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api, fmt, NewsItem, Signal, timeAgo } from "../api";
import { Change, ErrorBox, Loading, MiniTable, SignalBadge } from "../components/ui";

type Breadth = { advancers: number; decliners: number; buy: number; sell: number; hold: number; total: number };
type MarketBlock = { gainers: Signal[]; losers: Signal[]; strong_buy: Signal[]; strong_sell: Signal[]; breadth: Breadth };
type Overview = { indices: Signal[]; markets: Record<string, MarketBlock>; generated: string };

const MAIN_IDX = ["^NSEI", "^BSESN", "^NSEBANK", "^INDIAVIX", "^GSPC", "^IXIC", "^DJI", "^STI", "USDINR=X", "GC=F", "BZ=F", "^CNXIT"];

export default function Dashboard() {
  const [data, setData] = useState<Overview | null>(null);
  const [news, setNews] = useState<NewsItem[]>([]);
  const [err, setErr] = useState("");
  const [mkt, setMkt] = useState("NSE");

  useEffect(() => {
    api<Overview>("/api/overview").then(setData).catch((e) => setErr(e.message));
    api<{ rows: NewsItem[] }>("/api/news?limit=12").then((r) => setNews(r.rows)).catch(() => {});
  }, []);

  if (err) return <ErrorBox msg={err} />;
  if (!data) return <Loading />;
  const m = data.markets[mkt];
  const idx = MAIN_IDX.map((t) => data.indices.find((i) => i.ticker === t)).filter(Boolean) as Signal[];

  return (
    <>
      <div className="page-head">
        <h1>Market Overview</h1>
        <span className="muted small">Data as of {idx[0]?.date} · signals built {new Date(data.generated).toLocaleString()}</span>
      </div>

      <div className="idx-grid">
        {idx.map((i) => (
          <Link key={i.ticker} to={`/stock/${encodeURIComponent(i.ticker)}`} className="card idx">
            <div className="idx-name">{i.name}</div>
            <div className="idx-val">{fmt(i.close)}</div>
            <Change v={i.change_pct} />
          </Link>
        ))}
      </div>

      <div className="tabs">
        {Object.keys(data.markets).map((k) => (
          <button key={k} className={k === mkt ? "active" : ""} onClick={() => setMkt(k)}>{k}</button>
        ))}
      </div>

      {m && (
        <>
          <div className="breadth card">
            <div><b className="up">{m.breadth.advancers}</b><span>Advancing</span></div>
            <div><b className="down">{m.breadth.decliners}</b><span>Declining</span></div>
            <div className="bar">
              <div className="up-bg" style={{ flex: m.breadth.buy }} title={`BUY ${m.breadth.buy}`} />
              <div className="hold-bg" style={{ flex: m.breadth.hold }} title={`HOLD ${m.breadth.hold}`} />
              <div className="down-bg" style={{ flex: m.breadth.sell }} title={`SELL ${m.breadth.sell}`} />
            </div>
            <div className="small muted breadth-legend">
              <SignalBadge s="BUY" /> {m.breadth.buy} &nbsp; <SignalBadge s="HOLD" /> {m.breadth.hold} &nbsp; <SignalBadge s="SELL" /> {m.breadth.sell}
            </div>
          </div>

          <div className="grid2">
            <section className="card"><h3>Top BUY signals</h3><MiniTable rows={m.strong_buy} /></section>
            <section className="card"><h3>Top SELL signals</h3><MiniTable rows={m.strong_sell} /></section>
            <section className="card"><h3>Top gainers</h3><MiniTable rows={m.gainers} /></section>
            <section className="card"><h3>Top losers</h3><MiniTable rows={m.losers} /></section>
          </div>
        </>
      )}

      <section className="card">
        <div className="row-between"><h3>Latest news</h3><Link to="/news" className="small">All news →</Link></div>
        <ul className="news-list">
          {news.map((n) => (
            <li key={n.link}>
              <a href={n.link} target="_blank" rel="noreferrer">{n.title}</a>
              <div className="sub">{n.source} · {n.region} · {timeAgo(n.published)}</div>
            </li>
          ))}
        </ul>
      </section>
    </>
  );
}
