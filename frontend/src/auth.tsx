import { createContext, useContext, useEffect, useState, ReactNode } from "react";
import { api, token, User } from "./api";

type Ctx = {
  user: User | null; loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
};

const AuthCtx = createContext<Ctx>(null as unknown as Ctx);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!token.get()) { setLoading(false); return; }
    api<User>("/api/auth/me").then(setUser).catch(() => token.clear()).finally(() => setLoading(false));
  }, []);

  const handle = (r: { token: string; user: User }) => { token.set(r.token); setUser(r.user); };

  const value: Ctx = {
    user, loading,
    login: async (email, password) =>
      handle(await api("/api/auth/login", { method: "POST", body: JSON.stringify({ email, password }) })),
    register: async (name, email, password) =>
      handle(await api("/api/auth/register", { method: "POST", body: JSON.stringify({ name, email, password }) })),
    logout: () => { token.clear(); setUser(null); },
  };
  return <AuthCtx.Provider value={value}>{children}</AuthCtx.Provider>;
}

export const useAuth = () => useContext(AuthCtx);
