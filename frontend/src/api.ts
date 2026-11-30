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

// ---- Research engine (gated per-stock verdict) ----
export type Check = { key: string; label: string; status: "pass" | "fail" | "na"; detail: string; mandatory: boolean };
export type Plan = {
  entry: number; stop: number; stop_basis?: string; target1: number; target1_basis?: string;
  target2?: number; rr: number; risk_pct: number; horizon_days: number;
} | null;
export type Learned = { name: string; title: string; rule: string; avg_r: number; edge_r: number; trades: number };
export type Research = {
  ok: boolean; ticker: string; symbol: string; name: string; market: string; currency?: string; industry?: string | null;
  asof: string; close: number; change_pct: number;
  verdict: "BUY" | "WATCH" | "HOLD" | "EXIT" | "AVOID"; conviction: number; headline: string;
  checks: Check[]; checks_summary: { pass: number; known: number; total: number }; blockers: string[];
  plan: Plan; scores: Record<string, number>;
  regime: { label: string; score: number; detail?: string[]; vix?: number | null };
  news: { available: boolean; n: number; score: number; red_flags: { title: string }[];
          items?: { title: string; link: string; source: string; published: string | null }[] };
  fundamentals: { available: boolean; score: number; confidence: number; notes: string[] };
  learned: { active: Learned[]; fired: { side: number }[] };
  evidence: { track_record: { resolved: number; win_rate: number | null; avg_r: number | null; alpha_pct: number | null; reliable: boolean }; notes: string[] };
  earnings_in_days: number | null; disclaimer: string;
};
export type Pick = {
  ticker: string; symbol: string; name: string; market: string; verdict: string; conviction: number;
  close: number; change_pct: number; headline: string; plan: Plan;
  checks_summary: { pass: number; known: number; total: number }; blockers: string[]; news_n: number; news_score: number;
};
export type Picks = { generated: string | null; items: Pick[]; counts: Record<string, number>;
  regimes: Record<string, { label: string; score: number }> };
export type Position = {
  id: number; ticker: string; name: string; market: string; verdict: string; conviction: number;
  entry: number; stop: number; target: number; status: string; r: number | null; ret_pct: number | null;
  bench_ret_pct: number | null; created: string; asof: string; exit_date: string | null;
};
export type TrackRecord = {
  total: number; open: number; resolved: number; min_samples: number; reliable: boolean;
  win_rate?: number | null; avg_r?: number | null; alpha_pct?: number | null;
  open_positions: Position[]; recent: Position[];
};
