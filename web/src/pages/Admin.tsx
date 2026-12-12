import { useCallback, useState, type FormEvent } from "react";
import { api, ApiError } from "../api";
import { useAuth, useRole } from "../auth";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import type { ApiKey, User } from "../types";

export function CredentialsPage() {
  const { isAdmin } = useRole();
  const [keys, setKeys] = useState<ApiKey[] | null>(null);
  const [users, setUsers] = useState<User[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [newSecret, setNewSecret] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);

  const [keyName, setKeyName] = useState("");
  const [keyRole, setKeyRole] = useState("operator");
  const [userEmail, setUserEmail] = useState("");
  const [userPassword, setUserPassword] = useState("");
  const [userRole, setUserRole] = useState("viewer");
  const [formError, setFormError] = useState<string | null>(null);

  const load = useCallback(() => {
    if (!isAdmin) return;
    Promise.all([api.listApiKeys(50, 0), api.listUsers(50, 0)])
      .then(([k, u]) => { setKeys(k.items); setUsers(u.items); setError(null); })
      .catch(setError);
  }, [isAdmin]);
  usePolling(load, 15000, isAdmin);

  if (!isAdmin) {
    return (
      <div>
        <h1>Credentials</h1>
        <div className="state-box" role="alert">
          <strong>Admin role required</strong>
          <span>API keys and users are managed by tenant administrators. Your role: read-only for this page.</span>
        </div>
      </div>
    );
  }

  const createKey = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    try {
      const created = await api.createApiKey({ name: keyName.trim(), role: keyRole });
      setNewSecret(created.api_key ?? null);
      setCopied(false);
      setKeyName("");
      setNotice("API key created. Copy it now — it is shown only once.");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    }
  };

  const createUser = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    try {
      await api.createUser({ email: userEmail.trim(), password: userPassword, role: userRole });
      setUserEmail(""); setUserPassword("");
      setNotice("User created.");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    }
  };

  const copySecret = async () => {
    if (!newSecret) return;
    try {
      await navigator.clipboard.writeText(newSecret);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  };

  return (
    <div>
      <h1>Credentials</h1>
      <p className="subtitle">API keys are hashed at rest and shown once. Revoking takes effect immediately.</p>
      {notice && <div className="banner" role="status">{notice}</div>}
      {formError && <p className="form-error" role="alert">{formError}</p>}
      {newSecret && (
        <div className="panel" role="alert">
          <strong>New API key — copy it now, it will not be shown again:</strong>
          <div className="row" style={{ marginTop: 10 }}>
            <span className="secret-box mono" style={{ flex: 1 }}>{newSecret}</span>
            <button type="button" className="btn btn-secondary" onClick={() => void copySecret()}>
              {copied ? "Copied" : "Copy"}
            </button>
            <button type="button" className="btn btn-ghost" onClick={() => setNewSecret(null)}>Dismiss</button>
          </div>
        </div>
      )}

      <form className="panel" onSubmit={createKey}>
        <h2>Create API key</h2>
        <div className="form-grid">
          <Field label="Name">
            <input required value={keyName} onChange={(e) => setKeyName(e.target.value)} placeholder="e.g. billing-service" />
          </Field>
          <Field label="Role">
            <select value={keyRole} onChange={(e) => setKeyRole(e.target.value)}>
              <option value="operator">operator</option>
              <option value="viewer">viewer</option>
              <option value="admin">admin</option>
            </select>
          </Field>
        </div>
        <button type="submit" className="btn">Create key</button>
      </form>

      {error && !keys ? (
        <ErrorState error={error} onRetry={load} />
      ) : !keys ? (
        <Spinner label="Loading credentials…" />
      ) : keys.length === 0 ? (
        <EmptyState message="No API keys yet." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Name</th><th>Prefix</th><th>Role</th><th>Created</th><th>Last used</th><th>Status</th><th>Actions</th></tr></thead>
            <tbody>
              {keys.map((k) => (
                <tr key={k.id}>
                  <td><strong>{k.name}</strong></td>
                  <td className="mono">latch_{k.prefix}_…</td>
                  <td>{k.role}</td>
                  <td>{fmtDate(k.created_at)}</td>
                  <td>{fmtDate(k.last_used_at)}</td>
                  <td><StatusBadge status={k.revoked ? "REVOKED" : "ACTIVE"} /></td>
                  <td>
                    {!k.revoked && (
                      <ConfirmButton
                        label="Revoke"
                        confirmLabel="Confirm revoke"
                        onConfirm={() => {
                          api.revokeApiKey(k.id).then(load).catch((err: unknown) =>
                            setFormError(err instanceof ApiError ? err.message : "Revoke failed."));
                        }}
                      />
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      <h2 className="section-title">Users</h2>
      <form className="panel" onSubmit={createUser}>
        <h2>Create user</h2>
        <div className="form-grid">
          <Field label="Email">
            <input required type="email" value={userEmail} onChange={(e) => setUserEmail(e.target.value)} />
          </Field>
          <Field label="Password">
            <input required type="password" minLength={8} value={userPassword} onChange={(e) => setUserPassword(e.target.value)} autoComplete="new-password" />
          </Field>
          <Field label="Role">
            <select value={userRole} onChange={(e) => setUserRole(e.target.value)}>
              <option value="viewer">viewer</option>
              <option value="operator">operator</option>
              <option value="admin">admin</option>
            </select>
          </Field>
        </div>
        <button type="submit" className="btn">Create user</button>
      </form>
      {!users ? (
        <Spinner label="Loading users…" />
      ) : users.length === 0 ? (
        <EmptyState message="No users." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Email</th><th>Role</th><th>Active</th><th>Created</th></tr></thead>
            <tbody>
              {users.map((u) => (
                <tr key={u.id}>
                  <td>{u.email}</td>
                  <td>{u.role}</td>
                  <td>{u.is_active === false ? "No" : "Yes"}</td>
                  <td>{fmtDate(u.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export function HealthPage() {
  const [live, setLive] = useState<unknown>(null);
  const [ready, setReady] = useState<unknown>(null);
  const [metrics, setMetrics] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState<unknown>(null);

  const load = useCallback(() => {
    Promise.allSettled([api.healthLive(), api.healthReady(), api.metrics()]).then(([l, r, m]) => {
      setLive(l.status === "fulfilled" ? l.value : { status: "unreachable" });
      setReady(r.status === "fulfilled" ? r.value : { status: "unreachable" });
      if (m.status === "fulfilled") setMetrics(m.value);
      else setError(m.reason);
    });
  }, []);
  usePolling(load, 10000);

  const describe = (v: unknown): string => {
    if (v && typeof v === "object") return JSON.stringify(v);
    return String(v ?? "—");
  };

  return (
    <div>
      <h1>System health</h1>
      <p className="subtitle">Liveness, readiness (database), and live queue metrics for your tenant.</p>
      <div className="grid-cards">
        <div className="card">
          <div className="stat-label">Liveness</div>
          <div className="mono" style={{ marginTop: 6 }}>{describe(live)}</div>
        </div>
        <div className="card">
          <div className="stat-label">Readiness / database</div>
          <div className="mono" style={{ marginTop: 6 }}>{describe(ready)}</div>
        </div>
      </div>
      <h2 className="section-title">Metrics (tenant-scoped)</h2>
      {error && !metrics ? (
        <ErrorState error={error} onRetry={load} />
      ) : !metrics ? (
        <Spinner label="Loading metrics…" />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Metric</th><th>Value</th></tr></thead>
            <tbody>
              {Object.entries(metrics).map(([k, v]) => (
                <tr key={k}>
                  <td className="mono">{k}</td>
                  <td className="mono">{typeof v === "object" ? JSON.stringify(v) : String(v)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export function SettingsPage() {
  const { me } = useAuth();
  const [settings, setSettings] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState<unknown>(null);

  const load = useCallback(() => {
    api.settings().then((s) => { setSettings(s); setError(null); }).catch(setError);
  }, []);
  usePolling(load, 30000);

  return (
    <div>
      <h1>Settings</h1>
      <p className="subtitle">Runtime configuration is environment-managed (12-factor). Values below are read-only.</p>
      {error && !settings ? (
        <ErrorState error={error} onRetry={load} />
      ) : !settings ? (
        <Spinner label="Loading settings…" />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead><tr><th>Setting</th><th>Value</th></tr></thead>
            <tbody>
              {Object.entries(settings).map(([k, v]) => (
                <tr key={k}>
                  <td className="mono">{k}</td>
                  <td className="mono">{String(v)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      <div className="panel">
        <h2>Session</h2>
        <dl className="kv-grid">
          <div><dt>Tenant</dt><dd>{me?.tenant.name} ({me?.tenant.slug})</dd></div>
          <div><dt>Signed in as</dt><dd>{me?.user.email} — {me?.user.role}</dd></div>
          <div><dt>API base</dt><dd className="mono">{api.base}</dd></div>
        </dl>
        <p className="muted small" style={{ marginBottom: 0 }}>
          To change lease, heartbeat, concurrency, CORS, or rate-limit settings, update the
          environment variables documented in <code>.env.example</code> and restart the API/workers.
        </p>
      </div>
    </div>
  );
}
