/**
 * TypeScript client for the Latch durable workflow engine.
 *
 * Zero dependencies — uses global `fetch` (Node 18+ / browsers).
 *
 * ```ts
 * import { LatchClient } from "latch-sdk";
 * const client = new LatchClient("http://localhost:8000", { apiKey: "..." });
 * const run = await client.startRun("hello", { idempotencyKey: "order-1" });
 * const finished = await client.waitForRun(run.id);
 * ```
 */

export interface Page<T> {
  items: T[];
  total: number;
  limit: number;
  offset: number;
}

export interface Run {
  id: string;
  workflow_id: string;
  version: number;
  status: string;
  input: Record<string, unknown>;
  output: Record<string, unknown> | null;
  error: string | null;
  idempotency_key: string | null;
  [key: string]: unknown;
}

export interface Definition {
  id: string;
  workflow_id: string;
  version: number;
  name: string;
  [key: string]: unknown;
}

export class LatchError extends Error {
  readonly status: number;
  readonly code: string;
  readonly details: unknown;
  constructor(status: number, code: string, message: string, details?: unknown) {
    super(`${status} ${code}: ${message}`);
    this.name = "LatchError";
    this.status = status;
    this.code = code;
    this.details = details ?? null;
  }
}

export interface ActivitySpec {
  id: string;
  type: string;
  depends_on?: string[];
  input?: Record<string, unknown>;
  timeout_seconds?: number;
  max_attempts?: number;
  retry?: Record<string, unknown>;
}

const TERMINAL = new Set(["COMPLETED", "FAILED", "CANCELLED", "TIMED_OUT"]);

export class LatchClient {
  private readonly baseUrl: string;
  private token: string | null;
  private readonly maxRetries: number;
  private readonly retryBackoffMs: number;

  constructor(
    baseUrl = "http://localhost:8000",
    opts: { apiKey?: string; token?: string; maxRetries?: number; retryBackoffMs?: number } = {},
  ) {
    this.baseUrl = baseUrl.replace(/\/$/, "");
    this.token = opts.apiKey ?? opts.token ?? null;
    this.maxRetries = Math.max(0, opts.maxRetries ?? 2);
    this.retryBackoffMs = opts.retryBackoffMs ?? 200;
  }

  setToken(token: string): void {
    this.token = token;
  }

  private async request<T>(
    method: string,
    path: string,
    body?: unknown,
    extraHeaders: Record<string, string> = {},
  ): Promise<T> {
    const headers: Record<string, string> = { ...extraHeaders };
    if (this.token) headers["Authorization"] = `Bearer ${this.token}`;
    if (body !== undefined) headers["Content-Type"] = "application/json";
    // Retry transient failures (network errors, 5xx) with backoff; never 4xx.
    let resp: Response | undefined;
    let lastError: unknown;
    for (let attempt = 0; attempt <= this.maxRetries; attempt++) {
      try {
        resp = await fetch(`${this.baseUrl}${path}`, {
          method,
          headers,
          body: body === undefined ? undefined : JSON.stringify(body),
        });
      } catch (err) {
        lastError = err;
        if (attempt >= this.maxRetries) throw err;
        await new Promise((r) => setTimeout(r, this.retryBackoffMs * 2 ** attempt));
        continue;
      }
      if (resp.status >= 500 && attempt < this.maxRetries) {
        await new Promise((r) => setTimeout(r, this.retryBackoffMs * 2 ** attempt));
        continue;
      }
      break;
    }
    if (!resp) throw lastError instanceof Error ? lastError : new Error("request failed");
    if (resp.status === 204) return undefined as T;
    const data: unknown = await resp.json().catch(() => ({}));
    if (!resp.ok) {
      const err = (data as { error?: { code?: string; message?: string; details?: unknown } }).error;
      throw new LatchError(resp.status, err?.code ?? "HTTP_ERROR", err?.message ?? resp.statusText, err?.details);
    }
    return data as T;
  }

  private async paged<T>(path: string, params: Record<string, string> = {}): Promise<T[]> {
    const out: T[] = [];
    let offset = 0;
    const limit = 200;
    for (;;) {
      const q = new URLSearchParams({ ...params, limit: String(limit), offset: String(offset) });
      const page = await this.request<Page<T>>("GET", `${path}?${q}`);
      out.push(...page.items);
      if (out.length >= page.total || page.items.length < limit) return out;
      offset += limit;
    }
  }

  // Auth -----------------------------------------------------------------
  health(): Promise<{ status: string }> {
    return this.request("GET", "/health/live");
  }
  ready(): Promise<{ status: string; database?: string }> {
    return this.request("GET", "/health/ready");
  }
  bootstrap(b: { tenant_name: string; tenant_slug: string; admin_email: string; password: string }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/auth/bootstrap", b);
  }
  async login(tenantSlug: string, email: string, password: string) {
    // Machine-client flow: POST /auth/token returns a bearer token.
    // Browsers use /auth/login and receive a cookie instead (separate contract).
    const resp = await this.request<Record<string, unknown>>("POST", "/api/v1/auth/token", {
      tenant_slug: tenantSlug,
      email,
      password,
    });
    if (resp["mfa_required"]) {
      throw new LatchError(401, "MFA_REQUIRED", "MFA verification required", {
        mfa_ticket: resp["mfa_ticket"] as string,
      });
    }
    return resp;
  }
  mfaSetup() {
    return this.request<{ secret: string; otpauth_uri: string }>("POST", "/api/v1/auth/mfa/setup");
  }
  mfaConfirm(code: string) {
    return this.request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/confirm", { code });
  }
  mfaVerify(ticket: string, code: string) {
    return this.request<Record<string, unknown>>(
      "POST",
      "/api/v1/auth/mfa/verify",
      { ticket, code },
      { "X-Latch-Client": "machine" },
    );
  }
  mfaDisable(password: string) {
    return this.request<{ ok: boolean; enabled: boolean }>("POST", "/api/v1/auth/mfa/disable", { password });
  }
  requestPasswordReset(tenantSlug: string, email: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/request", {
      tenant_slug: tenantSlug,
      email,
    });
  }
  confirmPasswordReset(token: string, newPassword: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/password-reset/confirm", {
      token,
      new_password: newPassword,
    });
  }
  logout(): Promise<void> {
    return this.request("POST", "/api/v1/auth/logout");
  }
  me(): Promise<Record<string, unknown>> {
    return this.request("GET", "/api/v1/me");
  }
  changePassword(currentPassword: string, newPassword: string) {
    return this.request<{ ok: boolean }>("POST", "/api/v1/auth/change-password", {
      current_password: currentPassword,
      new_password: newPassword,
    });
  }
  oidcConfigured(): Promise<{ enabled: boolean }> {
    return this.request("GET", "/api/v1/auth/oidc/configured");
  }
  oidcLoginUrl(tenantSlug: string): string {
    return `${this.baseUrl}/api/v1/auth/oidc/login?tenant_slug=${encodeURIComponent(tenantSlug)}`;
  }

  // Users & API keys ------------------------------------------------------
  createUser(email: string, password: string, role: string = "viewer") {
    return this.request<Record<string, unknown>>("POST", "/api/v1/users", { email, password, role });
  }
  listUsers() {
    return this.paged<Record<string, unknown>>("/api/v1/users");
  }
  createApiKey(name: string, role = "operator", expiresDays?: number) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/api-keys", {
      name,
      role,
      ...(expiresDays ? { expires_days: expiresDays } : {}),
    });
  }
  listApiKeys() {
    return this.paged<Record<string, unknown>>("/api/v1/api-keys");
  }
  revokeApiKey(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/api-keys/${id}`);
  }

  // Definitions ----------------------------------------------------------
  createDefinition(
    workflowId: string,
    name: string,
    activities: ActivitySpec[],
    opts: { description?: string; timeoutSeconds?: number } = {},
  ) {
    return this.request<Definition>("POST", "/api/v1/workflow-definitions", {
      workflow_id: workflowId,
      name,
      activities,
      ...(opts.description ? { description: opts.description } : {}),
      ...(opts.timeoutSeconds ? { timeout_seconds: opts.timeoutSeconds } : {}),
    });
  }
  listDefinitions(workflowId?: string) {
    return this.paged<Definition>("/api/v1/workflow-definitions", workflowId ? { workflow_id: workflowId } : {});
  }
  getDefinition(id: string) {
    return this.request<Definition>("GET", `/api/v1/workflow-definitions/${id}`);
  }
  listVersions(workflowId: string) {
    return this.paged<Definition>(`/api/v1/workflows/${workflowId}/versions`);
  }
  getWorkflow(workflowId: string) {
    return this.request<Definition>("GET", `/api/v1/workflows/${workflowId}`);
  }
  rollbackWorkflow(workflowId: string, version: number) {
    return this.request<Definition>("POST", `/api/v1/workflows/${workflowId}/rollback`, { version });
  }

  // Runs -------------------------------------------------------------------
  startRun(
    workflowId: string,
    opts: { input?: Record<string, unknown>; version?: number; idempotencyKey?: string } = {},
  ) {
    return this.request<Run>("POST", "/api/v1/runs", {
      workflow_id: workflowId,
      input: opts.input ?? {},
      ...(opts.version !== undefined ? { version: opts.version } : {}),
      ...(opts.idempotencyKey ? { idempotency_key: opts.idempotencyKey } : {}),
    });
  }
  getRun(id: string) {
    return this.request<Run>("GET", `/api/v1/runs/${id}`);
  }
  listRuns(opts: { status?: string; workflowId?: string } = {}) {
    const params: Record<string, string> = {};
    if (opts.status) params["status"] = opts.status;
    if (opts.workflowId) params["workflow_id"] = opts.workflowId;
    return this.paged<Run>("/api/v1/runs", params);
  }
  cancelRun(id: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/cancel`);
  }
  retryRun(id: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/retry`);
  }
  signalRun(id: string, payload: Record<string, unknown> = {}, signal?: string) {
    return this.request<Run>("POST", `/api/v1/runs/${id}/signal`, {
      payload,
      ...(signal ? { signal } : {}),
    });
  }
  runEvents(id: string) {
    return this.paged<Record<string, unknown>>(`/api/v1/runs/${id}/events`);
  }
  async waitForRun(id: string, timeoutMs = 300_000, pollMs = 500): Promise<Run> {
    const deadline = Date.now() + timeoutMs;
    for (;;) {
      const run = await this.getRun(id);
      if (TERMINAL.has(run.status)) return run;
      if (Date.now() > deadline) throw new Error(`run ${id} did not finish within ${timeoutMs}ms (status=${run.status})`);
      await new Promise((r) => setTimeout(r, pollMs));
    }
  }

  // Schedules / signals -----------------------------------------------------
  createSchedule(workflowId: string, cron: string, opts: { input?: Record<string, unknown>; version?: number } = {}) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/schedules", {
      workflow_id: workflowId,
      cron,
      input: opts.input ?? {},
      ...(opts.version !== undefined ? { version: opts.version } : {}),
    });
  }
  listSchedules() {
    return this.paged<Record<string, unknown>>("/api/v1/schedules");
  }
  setScheduleEnabled(id: string, enabled: boolean) {
    return this.request<Record<string, unknown>>("PATCH", `/api/v1/schedules/${id}`, { enabled });
  }
  deleteSchedule(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/schedules/${id}`);
  }
  pendingSignals() {
    return this.paged<Record<string, unknown>>("/api/v1/signals/pending");
  }
  deliverSignal(activityPk: string, payload: Record<string, unknown> = {}) {
    return this.request<Run>("POST", `/api/v1/signals/activities/${activityPk}/deliver`, { payload });
  }

  // Operations ---------------------------------------------------------------
  listWorkers() {
    return this.paged<Record<string, unknown>>("/api/v1/workers");
  }
  queueHealth() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/queue/health");
  }
  deadLetter() {
    return this.paged<Record<string, unknown>>("/api/v1/queue/dead-letter");
  }
  usage() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/tenants/me/usage");
  }
  setQuotas(b: { max_runs_per_day?: number; max_active_runs?: number }) {
    return this.request<Record<string, unknown>>("PATCH", "/api/v1/tenants/me/quotas", b);
  }
  outbox(status?: string) {
    return this.paged<Record<string, unknown>>("/api/v1/outbox", status ? { status } : {});
  }
  listNotifications() {
    return this.paged<Record<string, unknown>>("/api/v1/notifications");
  }
  createNotification(b: { name: string; kind: string; target: string; secret?: string; events?: string[] }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/notifications", b);
  }
  deleteNotification(id: string): Promise<void> {
    return this.request("DELETE", `/api/v1/notifications/${id}`);
  }
  runRetention(days: number) {
    return this.request<{ deleted_runs: number; retention_days: number }>("POST", "/api/v1/admin/retention/run", { days });
  }
  listPlatformTenants() {
    return this.request<Page<Record<string, unknown>>>("GET", "/api/v1/platform/tenants");
  }
  createPlatformTenant(b: { name: string; slug: string; admin_email: string; admin_password: string }) {
    return this.request<Record<string, unknown>>("POST", "/api/v1/platform/tenants", b);
  }
  setTenantSuspended(id: string, suspended: boolean) {
    return this.request<Record<string, unknown>>("PATCH", `/api/v1/platform/tenants/${id}`, { suspended });
  }
  settings() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/settings");
  }
  metrics() {
    return this.request<Record<string, unknown>>("GET", "/api/v1/metrics");
  }
}
