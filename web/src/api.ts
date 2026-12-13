import type {
  ApiKey,
  Definition,
  Me,
  OutboxRow,
  Paged,
  QueueHealth,
  Run,
  RunEvent,
  Schedule,
  Usage,
  User,
  Worker,
} from "./types";

const ENV_BASE: string =
  (import.meta.env.VITE_API_URL as string | undefined) ?? "http://localhost:8000";
// Use the page's own hostname for the API origin so the session cookie is
// same-site (localhost page -> localhost API, 127.0.0.1 page -> 127.0.0.1 API).
const BASE: string = ENV_BASE.replace("://localhost", `://${window.location.hostname}`);

/**
 * Browser authentication is cookie-based: the server sets an HttpOnly
 * `latch_session` cookie at login; this module never stores bearer tokens
 * in web storage. Mutating requests echo the readable `latch_csrf` cookie
 * as X-CSRF-Token (double-submit pattern enforced server-side).
 */
function csrfTokenFromCookie(): string | null {
  const match = document.cookie.match(/(?:^|;\s*)latch_csrf=([^;]*)/);
  return match ? decodeURIComponent(match[1]) : null;
}

export class ApiError extends Error {
  status: number;
  code: string;
  details: unknown;
  constructor(status: number, code: string, message: string, details: unknown) {
    super(message);
    this.status = status;
    this.code = code;
    this.details = details;
  }
}

async function request<T>(method: string, path: string, body?: unknown): Promise<T> {
  const headers: Record<string, string> = {};
  if (method !== "GET" && method !== "HEAD") {
    const csrf = csrfTokenFromCookie();
    if (csrf) headers["X-CSRF-Token"] = csrf;
  }
  if (body !== undefined) headers["Content-Type"] = "application/json";
  let resp: Response;
  try {
    resp = await fetch(`${BASE}${path}`, {
      method,
      headers,
      credentials: "include", // send the HttpOnly session cookie
      body: body !== undefined ? JSON.stringify(body) : undefined,
    });
  } catch {
    throw new ApiError(0, "NETWORK_ERROR", `Cannot reach the Latch API at ${BASE}. Is the server running?`, null);
  }
  if (resp.status === 204) return undefined as T;
  const data: unknown = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    const err = (data as { error?: { code?: string; message?: string; details?: unknown } }).error;
    if (resp.status === 401 && !path.includes("/auth/") && window.location.pathname !== "/login") {
      // Preserve ?tenant= deep-links through the hard redirect as well.
      const tenant = new URLSearchParams(window.location.search).get("tenant");
      window.location.replace(tenant ? `/login?tenant=${encodeURIComponent(tenant)}` : "/login");
    }
    throw new ApiError(resp.status, err?.code ?? "HTTP_ERROR", err?.message ?? resp.statusText, err?.details ?? null);
  }
  return data as T;
}

interface AuthResponse {
  tenant: Me["tenant"];
  user: User;
  access_token: string;
  token_type: string;
}

export const api = {
  base: BASE,
  healthLive: () => request<{ status: string }>("GET", "/health/live"),
  healthReady: () => request<{ status: string; database?: string }>("GET", "/health/ready"),
  bootstrap: (b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) =>
    request<AuthResponse>("POST", "/api/v1/auth/bootstrap", b),
  login: (b: { tenant_slug: string; email: string; password: string }) =>
    request<AuthResponse>("POST", "/api/v1/auth/login", b),
  logout: () => request<void>("POST", "/api/v1/auth/logout"),
  changePassword: (current: string, next: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/change-password", {
      current_password: current,
      new_password: next,
    }),
  me: () => request<Me>("GET", "/api/v1/me"),

  listUsers: (limit = 50, offset = 0) =>
    request<Paged<User>>("GET", `/api/v1/users?limit=${limit}&offset=${offset}`),
  createUser: (b: { email: string; password: string; role: string }) =>
    request<User>("POST", "/api/v1/users", b),

  listApiKeys: (limit = 50, offset = 0) =>
    request<Paged<ApiKey>>("GET", `/api/v1/api-keys?limit=${limit}&offset=${offset}`),
  createApiKey: (b: { name: string; role: string; expires_days?: number }) =>
    request<ApiKey>("POST", "/api/v1/api-keys", b),
  revokeApiKey: (id: string) => request<void>("DELETE", `/api/v1/api-keys/${id}`),

  listDefinitions: (workflowId: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (workflowId) q.set("workflow_id", workflowId);
    return request<Paged<Definition>>("GET", `/api/v1/workflow-definitions?${q}`);
  },
  getDefinition: (id: string) => request<Definition>("GET", `/api/v1/workflow-definitions/${id}`),
  createDefinition: (b: unknown) => request<Definition>("POST", "/api/v1/workflow-definitions", b),

  listRuns: (status: string | null, workflowId: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (status) q.set("status", status);
    if (workflowId) q.set("workflow_id", workflowId);
    return request<Paged<Run>>("GET", `/api/v1/runs?${q}`);
  },
  getRun: (id: string) => request<Run>("GET", `/api/v1/runs/${id}`),
  startRun: (b: { workflow_id: string; version?: number; input?: Record<string, unknown>; idempotency_key?: string }) =>
    request<Run>("POST", "/api/v1/runs", b),
  cancelRun: (id: string) => request<Run>("POST", `/api/v1/runs/${id}/cancel`),
  retryRun: (id: string) => request<Run>("POST", `/api/v1/runs/${id}/retry`),
  runEvents: (id: string, limit = 100, offset = 0) =>
    request<Paged<RunEvent>>("GET", `/api/v1/runs/${id}/events?limit=${limit}&offset=${offset}`),
  signalRun: (id: string, signal: string | null, payload: Record<string, unknown>) =>
    request<Run>("POST", `/api/v1/runs/${id}/signal`, {
      ...(signal ? { signal } : {}),
      payload,
    }),

  listSchedules: (limit = 50, offset = 0) =>
    request<Paged<Schedule>>("GET", `/api/v1/schedules?limit=${limit}&offset=${offset}`),
  createSchedule: (b: { workflow_id: string; cron: string; version?: number; input?: Record<string, unknown> }) =>
    request<Schedule>("POST", "/api/v1/schedules", b),
  setScheduleEnabled: (id: string, enabled: boolean) =>
    request<Schedule>("PATCH", `/api/v1/schedules/${id}`, { enabled }),
  deleteSchedule: (id: string) => request<void>("DELETE", `/api/v1/schedules/${id}`),
  runRetention: (days: number) =>
    request<{ deleted_runs: number; retention_days: number }>("POST", "/api/v1/admin/retention/run", { days }),
  rollbackWorkflow: (workflowId: string, version: number) =>
    request<Definition>("POST", `/api/v1/workflows/${workflowId}/rollback`, { version }),
  setQuotas: (b: { max_runs_per_day?: number; max_active_runs?: number }) =>
    request<{ tenant_slug: string; max_runs_per_day: number; max_active_runs: number }>(
      "PATCH",
      "/api/v1/tenants/me/quotas",
      b,
    ),

  listWorkers: (limit = 50, offset = 0) =>
    request<Paged<Worker>>("GET", `/api/v1/workers?limit=${limit}&offset=${offset}`),
  queueHealth: () => request<QueueHealth>("GET", "/api/v1/queue/health"),
  deadLetter: (limit = 50, offset = 0) =>
    request<Paged<import("./types").Activity>>("GET", `/api/v1/queue/dead-letter?limit=${limit}&offset=${offset}`),
  usage: () => request<Usage>("GET", "/api/v1/tenants/me/usage"),
  outbox: (status: string | null, limit = 50, offset = 0) => {
    const q = new URLSearchParams({ limit: String(limit), offset: String(offset) });
    if (status) q.set("status", status);
    return request<Paged<OutboxRow>>("GET", `/api/v1/outbox?${q}`);
  },
  settings: () => request<Record<string, unknown>>("GET", "/api/v1/settings"),
  metrics: () => request<Record<string, unknown>>("GET", "/api/v1/metrics"),

  oidcConfigured: () => request<{ enabled: boolean }>("GET", "/api/v1/auth/oidc/configured"),
  oidcLoginUrl: (tenantSlug: string) =>
    `${BASE}/api/v1/auth/oidc/login?tenant_slug=${encodeURIComponent(tenantSlug)}`,
  mfaSetup: () => request<{ secret: string; otpauth_uri: string }>("POST", "/api/v1/auth/mfa/setup"),
  mfaConfirm: (code: string) => request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/confirm", { code }),
  mfaDisable: (password: string) => request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/disable", { password }),
  mfaVerify: (ticket: string, code: string) =>
    request<AuthResponse>("POST", "/api/v1/auth/mfa/verify", { ticket, code }),
  requestPasswordReset: (tenantSlug: string, email: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/request", {
      tenant_slug: tenantSlug,
      email,
    }),
  confirmPasswordReset: (token: string, newPassword: string) =>
    request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/confirm", {
      token,
      new_password: newPassword,
    }),

  pendingSignals: (limit = 50, offset = 0) =>
    request<Paged<import("./types").Activity>>("GET", `/api/v1/signals/pending?limit=${limit}&offset=${offset}`),
  deliverSignal: (activityPk: string, payload: Record<string, unknown>) =>
    request<Run>("POST", `/api/v1/signals/activities/${activityPk}/deliver`, { payload }),

  listPlatformTenants: () => request<Paged<import("./types").TenantSummary>>("GET", "/api/v1/platform/tenants"),
  createPlatformTenant: (b: { name: string; slug: string; admin_email: string; admin_password: string }) =>
    request<import("./types").TenantSummary>("POST", "/api/v1/platform/tenants", b),
  setTenantSuspended: (id: string, suspended: boolean) =>
    request<import("./types").TenantSummary>("PATCH", `/api/v1/platform/tenants/${id}`, { suspended }),
  setPlatformQuotas: (id: string, b: { max_runs_per_day?: number; max_active_runs?: number }) =>
    request<import("./types").TenantSummary>("PATCH", `/api/v1/platform/tenants/${id}/quotas`, b),

  listNotifications: (limit = 50, offset = 0) =>
    request<Paged<import("./types").NotificationChannel>>("GET", `/api/v1/notifications?limit=${limit}&offset=${offset}`),
  createNotification: (b: { name: string; kind: string; target: string; secret?: string; events: string[] }) =>
    request<import("./types").NotificationChannel>("POST", "/api/v1/notifications", b),
  deleteNotification: (id: string) => request<void>("DELETE", `/api/v1/notifications/${id}`),
};
