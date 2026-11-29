import { useEffect, useState } from "react";
import { api, NewsItem, timeAgo } from "../api";
import { ErrorBox, Loading } from "../components/ui";

export default function News() {
  const [region, setRegion] = useState("ALL");
  const [q, setQ] = useState("");
  const [rows, setRows] = useState<NewsItem[] | null>(null);
  const [total, setTotal] = useState(0);
  const [err, setErr] = useState("");

  useEffect(() => {
    const qs = new URLSearchParams({ region, q, limit: "100" });
    api<{ total: number; rows: NewsItem[] }>(`/api/news?${qs}`)
      .then((r) => { setRows(r.rows); setTotal(r.total); }).catch((e) => setErr(e.message));
  }, [region, q]);

  return (
    <>
      <div className="page-head"><h1>News</h1><span className="muted small">{total} articles</span></div>
      <div className="filters">
        <div className="tabs inline">
          {[["ALL", "All"], ["IN", "India"], ["US", "US"], ["SG", "Singapore"]].map(([k, l]) => (
            <button key={k} className={region === k ? "active" : ""} onClick={() => setRegion(k)}>{l}</button>
          ))}
        </div>
        <input placeholder="Search headlines…" onKeyDown={(e) => e.key === "Enter" && setQ((e.target as HTMLInputElement).value)} />
      </div>
      {err && <ErrorBox msg={err} />}
      {!rows ? <Loading /> : (
        <div className="card">
          <ul className="news-list big">
            {rows.map((n) => (
              <li key={n.link}>
                <a href={n.link} target="_blank" rel="noreferrer">{n.title}</a>
                {n.summary && <p className="muted small">{n.summary}</p>}
                <div className="sub">{n.source} · {n.region} · {timeAgo(n.published)}</div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </>
  );
}
