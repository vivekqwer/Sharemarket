import { ReactNode, useState } from "react";
import { NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "../auth";

const NAV = [
  { to: "/", label: "Dashboard", icon: "◧" },
  { to: "/picks", label: "Picks", icon: "✓" },
  { to: "/signals", label: "Signals", icon: "⚡" },
  { to: "/watchlist", label: "Watchlist", icon: "★" },
  { to: "/track-record", label: "Track record", icon: "◷" },
  { to: "/news", label: "News", icon: "▤" },
  { to: "/knowledge", label: "Knowledge", icon: "◎" },
];

export default function Layout({ children }: { children: ReactNode }) {
  const { user, logout } = useAuth();
  const nav = useNavigate();
  const [q, setQ] = useState("");
  const [open, setOpen] = useState(false);

  return (
    <div className="shell">
      <aside className={`side ${open ? "open" : ""}`}>
        <div className="brand">Trade<span>Signal</span></div>
        <nav>
          {NAV.map((n) => (
            <NavLink key={n.to} to={n.to} end={n.to === "/"} onClick={() => setOpen(false)}>
              <span className="ico">{n.icon}</span>{n.label}
            </NavLink>
          ))}
          {user?.role === "admin" && (
            <NavLink to="/admin" onClick={() => setOpen(false)}><span className="ico">⚙</span>Admin</NavLink>
          )}
        </nav>
        <div className="side-foot">
          <div className="who">{user?.name}<small>{user?.plan?.toUpperCase()} · {user?.role}</small></div>
          <button className="btn ghost sm" onClick={() => { logout(); nav("/login"); }}>Logout</button>
        </div>
      </aside>
      <main>
        <header className="top">
          <button className="btn ghost sm menu" onClick={() => setOpen(!open)}>☰</button>
          <form onSubmit={(e) => { e.preventDefault(); if (q.trim()) nav(`/signals?q=${encodeURIComponent(q.trim())}`); }}>
            <input className="search" placeholder="Search stock (e.g. RELIANCE, AAPL, DBS)…" value={q} onChange={(e) => setQ(e.target.value)} />
          </form>
        </header>
        <div className="content">{children}</div>
        <footer className="disclaimer">
          Signals are generated automatically from technical indicators on delayed public data. They are not investment advice
          and can be wrong. Past hit-rate does not guarantee future results. Trade at your own risk.
        </footer>
      </main>
    </div>
  );
}
