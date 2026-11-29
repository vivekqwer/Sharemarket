export type User = { id: number; name: string; email: string; role: string; plan: string };

export type Signal = {
  ticker: string; symbol: string; name: string; market?: string; industry?: string | null;
  close: number; change_pct: number; score: number; signal: "BUY" | "SELL" | "HOLD";
  strength?: string; entry?: number; stop_loss?: number | null; target?: number | null;
  hit_rate?: number | null; hit_samples?: number; rsi?: number; vol_ratio?: number; date?: string;
  macd_hist?: number; sma50?: number; sma200?: number; atr?: number; high52?: number; low52?: number;
  reasons?: string[];
};

export type NewsItem = { title: string; link: string; source: string; region: string; published: string | null; summary: string };

const TOKEN_KEY = "ts_token";

export const token = {
  get: () => { try { return localStorage.getItem(TOKEN_KEY); } catch { return null; } },
  set: (t: string) => { try { localStorage.setItem(TOKEN_KEY, t); } catch { /* ignore */ } },
  clear: () => { try { localStorage.removeItem(TOKEN_KEY); } catch { /* ignore */ } },
};

export async function api<T>(path: string, opts: RequestInit = {}): Promise<T> {
  const headers: Record<string, string> = { "Content-Type": "application/json" };
  const t = token.get();
  if (t) headers.Authorization = `Bearer ${t}`;
  const res = await fetch(path, { ...opts, headers: { ...headers, ...(opts.headers as object) } });
  if (res.status === 401 && !path.startsWith("/api/auth")) {
    token.clear();
    window.location.href = "/login";
  }
  const body = await res.json().catch(() => ({}));
  if (!res.ok) {
    const d = (body as { detail?: unknown }).detail;
    throw new Error(typeof d === "string" ? d : Array.isArray(d) ? d.map((x: { msg: string }) => x.msg).join(", ") : `Error ${res.status}`);
  }
  return body as T;
}

export const fmt = (n: number | null | undefined, d = 2) =>
  n === null || n === undefined || Number.isNaN(n) ? "—" : n.toLocaleString("en-IN", { maximumFractionDigits: d, minimumFractionDigits: d });

export const timeAgo = (iso: string | null) => {
  if (!iso) return "";
  const s = (Date.now() - new Date(iso).getTime()) / 1000;
  if (s < 3600) return `${Math.max(1, Math.round(s / 60))}m ago`;
  if (s < 86400) return `${Math.round(s / 3600)}h ago`;
  return `${Math.round(s / 86400)}d ago`;
};
