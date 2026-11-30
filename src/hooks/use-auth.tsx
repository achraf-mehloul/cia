import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { authApi, getToken, setToken, type ApiUser } from "@/lib/api";
type AuthCtx = {
  user: ApiUser | null; isAdmin: boolean; loading: boolean;
  login: (email: string, password: string) => Promise<ApiUser>;
  register: (payload: Record<string, unknown>) => Promise<ApiUser>;
  logout: () => void; refresh: () => Promise<void>;
};
const Ctx = createContext<AuthCtx | null>(null);
export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<ApiUser | null>(null);
  const [loading, setLoading] = useState(true);
  const refresh = async () => {
    if (!getToken()) { setUser(null); setLoading(false); return; }
    try { setUser(await authApi.me()); }
    catch { setToken(null); setUser(null); }
    finally { setLoading(false); }
  };
  useEffect(() => { refresh(); }, []);
  const login = async (email: string, password: string) => {
    const res = await authApi.login(email, password);
    setToken(res.token); setUser(res.user); return res.user;
  };
  const register = async (payload: Record<string, unknown>) => {
    const res = await authApi.register(payload);
    setToken(res.token); setUser(res.user); return res.user;
  };
  const logout = () => { setToken(null); setUser(null); };
  return <Ctx.Provider value={{ user, isAdmin: user?.is_admin === true, loading, login, register, logout, refresh }}>{children}</Ctx.Provider>;
}
export function useAuth() {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}
