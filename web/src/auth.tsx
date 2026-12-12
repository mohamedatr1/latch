import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";
import { api } from "./api";
import type { Me } from "./types";

interface AuthState {
  me: Me | null;
  loading: boolean;
  login: (
    tenantSlug: string,
    email: string,
    password: string,
  ) => Promise<{ mfaTicket: string } | null>;
  bootstrap: (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) => Promise<void>;
  logout: () => Promise<void>;
  refresh: () => Promise<void>;
}

const Ctx = createContext<AuthState | null>(null);

/**
 * Browser auth is server-managed: the API sets an HttpOnly session cookie
 * at login. This module never sees or stores a bearer token — identity
 * comes from `GET /me` with the cookie attached by the browser.
 */
export function AuthProvider({ children }: { children: ReactNode }) {
  const [me, setMe] = useState<Me | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  const refresh = useCallback(async () => {
    try {
      const data = await api.me();
      setMe(data);
    } catch {
      setMe(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refresh();
  }, [refresh]);

  const login = useCallback(async (tenantSlug: string, email: string, password: string) => {
    const resp = (await api.login({ tenant_slug: tenantSlug, email, password })) as {
      access_token?: string;
      mfa_required?: boolean;
      mfa_ticket?: string;
      tenant?: Me["tenant"];
      user?: Me["user"];
    };
    if (resp.mfa_required && resp.mfa_ticket) {
      return { mfaTicket: resp.mfa_ticket };
    }
    if (!resp.tenant || !resp.user) {
      throw new Error("Unexpected login response");
    }
    setMe({ tenant: resp.tenant, user: resp.user });
    return null;
  }, []);

  const bootstrap = useCallback(async (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) => {
    const resp = await api.bootstrap(b);
    setMe({ tenant: resp.tenant, user: resp.user });
  }, []);

  const logout = useCallback(async () => {
    try {
      await api.logout();
    } catch {
      /* local state is cleared regardless */
    }
    setMe(null);
  }, []);

  return <Ctx.Provider value={{ me, loading, login, bootstrap, logout, refresh }}>{children}</Ctx.Provider>;
}

export function useAuth(): AuthState {
  const ctx = useContext(Ctx);
  if (!ctx) throw new Error("useAuth must be used within AuthProvider");
  return ctx;
}

export function useRole(): { role: string; isAdmin: boolean; canOperate: boolean } {
  const { me } = useAuth();
  const role = me?.user.role ?? "viewer";
  return { role, isAdmin: role === "admin", canOperate: role === "admin" || role === "operator" };
}
