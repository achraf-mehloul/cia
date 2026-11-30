const BASE = "";
export function getToken(): string | null { return localStorage.getItem("cia_token"); }
export function setToken(token: string | null) {
  if (token) localStorage.setItem("cia_token", token);
  else localStorage.removeItem("cia_token");
}
type ApiOptions = Omit<RequestInit, "body"> & { body?: unknown; auth?: boolean };
export async function api<T = any>(path: string, opts: ApiOptions = {}): Promise<T> {
  const { body, auth = true, headers, ...rest } = opts;
  const h = new Headers(headers);
  if (body !== undefined && !(body instanceof FormData)) h.set("Content-Type", "application/json");
  if (auth) { const t = getToken(); if (t) h.set("Authorization", `Bearer ${t}`); }
  const res = await fetch(`${BASE}${path}`, { ...rest, headers: h, body: body === undefined ? undefined : body instanceof FormData ? body : JSON.stringify(body) });
  const text = await res.text();
  const data = text ? JSON.parse(text) : null;
  if (!res.ok) throw new Error((data && (data.error || data.msg)) || `HTTP ${res.status}`);
  return data as T;
}
export type ApiUser = {
  id: number; email: string; is_admin: boolean;
  profile: { first_name: string; last_name: string; date_of_birth: string | null; major: string | null; academic_year: string | null; interests: string | null; bio: string | null } | null;
};
export const authApi = {
  login: (email: string, password: string) => api<{ token: string; user: ApiUser }>("/api/auth/login", { method: "POST", body: { email, password }, auth: false }),
  register: (payload: Record<string, unknown>) => api<{ token: string; user: ApiUser }>("/api/auth/register", { method: "POST", body: payload, auth: false }),
  me: () => api<ApiUser>("/api/auth/me"),
};
