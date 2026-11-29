import { useEffect, useState } from "react";
import { api } from "../api";
import { useAuth } from "../auth";
import { Loading } from "../components/ui";

type U = { id: number; name: string; email: string; role: string; plan: string; active: boolean; created: string };
type Status = {
  price_files: Record<string, number>; news: number; signals_updated: string | null;
  youtube: Record<string, { videos: number; transcripts: number }>;
};

export default function Admin() {
  const { user } = useAuth();
  const [users, setUsers] = useState<U[] | null>(null);
  const [st, setSt] = useState<Status | null>(null);
  const load = () => api<U[]>("/api/admin/users").then(setUsers);
  useEffect(() => { load(); api<Status>("/api/status").then(setSt); }, []);

  const update = async (id: number, q: string) => { await api(`/api/admin/users/${id}?${q}`, { method: "POST" }); load(); };

  return (
    <>
      <div className="page-head"><h1>Admin</h1></div>
      <section className="card">
        <h3>Data status</h3>
        {!st ? <Loading /> : (
          <div className="stat-grid">
            {Object.entries(st.price_files).map(([k, v]) => <div key={k}><b>{v}</b><span>{k} price files</span></div>)}
            <div><b>{st.news}</b><span>news articles</span></div>
            <div><b>{st.signals_updated ?? "—"}</b><span>signals updated</span></div>
            {Object.entries(st.youtube).map(([k, v]) => <div key={k}><b>{v.transcripts}/{v.videos}</b><span>@{k} transcripts</span></div>)}
          </div>
        )}
      </section>
      <section className="card flush scroll-x">
        <h3 className="pad">Users</h3>
        {!users ? <Loading /> : (
          <table className="tbl">
            <thead><tr><th>Name</th><th>Email</th><th>Role</th><th>Plan</th><th>Status</th><th>Joined</th><th /></tr></thead>
            <tbody>
              {users.map((u) => (
                <tr key={u.id}>
                  <td>{u.name}</td><td>{u.email}</td><td>{u.role}</td>
                  <td><span className={`badge ${u.plan === "pro" ? "buy" : "hold"}`}>{u.plan}</span></td>
                  <td>{u.active ? "Active" : <span className="down">Disabled</span>}</td>
                  <td className="muted small">{u.created.slice(0, 10)}</td>
                  <td className="num">
                    {u.id !== user?.id && (
                      <>
                        <button className="btn ghost sm" onClick={() => update(u.id, `plan=${u.plan === "pro" ? "free" : "pro"}`)}>{u.plan === "pro" ? "Make free" : "Make pro"}</button>{" "}
                        <button className="btn ghost sm" onClick={() => update(u.id, `active=${!u.active}`)}>{u.active ? "Disable" : "Enable"}</button>
                      </>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </>
  );
}
