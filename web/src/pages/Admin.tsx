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
  const { isAdmin } = useRole();
  const [settings, setSettings] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState<unknown>(null);

  const [currentPw, setCurrentPw] = useState("");
  const [newPw, setNewPw] = useState("");
  const [confirmPw, setConfirmPw] = useState("");
  const [pwBusy, setPwBusy] = useState(false);
  const [pwMsg, setPwMsg] = useState<string | null>(null);
  const [pwError, setPwError] = useState<string | null>(null);

  const [retentionDays, setRetentionDays] = useState("30");
  const [retBusy, setRetBusy] = useState(false);
  const [retMsg, setRetMsg] = useState<string | null>(null);

  const load = useCallback(() => {
    api.settings().then((s) => { setSettings(s); setError(null); }).catch(setError);
  }, []);
  usePolling(load, 30000);

  const onChangePassword = async (e: FormEvent) => {
    e.preventDefault();
    setPwMsg(null);
    setPwError(null);
    if (newPw !== confirmPw) {
      setPwError("New password and confirmation do not match.");
      return;
    }
    setPwBusy(true);
    try {
      await api.changePassword(currentPw, newPw);
      setPwMsg("Password updated. Other sessions were signed out.");
      setCurrentPw(""); setNewPw(""); setConfirmPw("");
    } catch (err) {
      setPwError(err instanceof ApiError ? `${err.message} (${err.code})` : "Password change failed.");
    } finally {
      setPwBusy(false);
    }
  };

  const onRunRetention = async (e: FormEvent) => {
    e.preventDefault();
    setRetMsg(null);
    setRetBusy(true);
    try {
      const result = await api.runRetention(Number(retentionDays));
      setRetMsg(`Deleted ${result.deleted_runs} terminal run(s) older than ${result.retention_days} day(s).`);
    } catch (err) {
      setRetMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Retention run failed.");
    } finally {
      setRetBusy(false);
    }
  };

  return (
    <div>
      <h1>Settings</h1>
      <p className="subtitle">Runtime configuration is environment-managed (12-factor). Values below are read-only.</p>

      <form className="panel" onSubmit={onChangePassword}>
        <h2>Change password</h2>
        {pwMsg && <div className="banner" role="status">{pwMsg}</div>}
        {pwError && <p className="form-error" role="alert">{pwError}</p>}
        <div className="form-grid">
          <Field label="Current password">
            <input required type="password" value={currentPw} onChange={(e) => setCurrentPw(e.target.value)} autoComplete="current-password" />
          </Field>
          <Field label="New password">
            <input required type="password" minLength={8} value={newPw} onChange={(e) => setNewPw(e.target.value)} autoComplete="new-password" />
          </Field>
          <Field label="Confirm new password">
            <input required type="password" minLength={8} value={confirmPw} onChange={(e) => setConfirmPw(e.target.value)} autoComplete="new-password" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={pwBusy}>
          {pwBusy ? "Updating…" : "Update password"}
        </button>
        <p className="muted small" style={{ marginBottom: 0 }}>
          Your other sessions are signed out when the password changes.
        </p>
      </form>

      {isAdmin && <QuotasPanel />}

      {isAdmin && (
        <form className="panel" onSubmit={onRunRetention}>
          <h2>Retention cleanup</h2>
          <p className="muted small" style={{ marginTop: 0 }}>
            Delete this tenant&apos;s terminal runs (completed / failed / cancelled / timed-out) older than the
            given number of days, together with their activities, events and outbox rows. This cannot be undone.
          </p>
          {retMsg && <div className="banner" role="status">{retMsg}</div>}
          <div className="form-grid">
            <Field label="Retention window (days)">
              <input required type="number" min={1} max={3650} value={retentionDays} onChange={(e) => setRetentionDays(e.target.value)} />
            </Field>
          </div>
          <button type="submit" className="btn btn-danger" disabled={retBusy}>
            {retBusy ? "Running…" : "Run cleanup now"}
          </button>
        </form>
      )}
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
      <MfaPanel />
      {isAdmin && <NotificationsPanel />}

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

function QuotasPanel() {
  const [perDay, setPerDay] = useState<string>("");
  const [active, setActive] = useState<string>("");
  const [usageLine, setUsageLine] = useState<string | null>(null);
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => {
    api.usage()
      .then((u) => {
        if (u.quotas) {
          setPerDay(String(u.quotas.max_runs_per_day));
          setActive(String(u.quotas.max_active_runs));
          setUsageLine(
            `Today: ${u.quotas.runs_today} run(s) started · ${u.quotas.active_runs} currently active`,
          );
        }
      })
      .catch(() => undefined);
  }, []);
  usePolling(load, 30000);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      const r = await api.setQuotas({
        max_runs_per_day: Number(perDay) || 0,
        max_active_runs: Number(active) || 0,
      });
      setMsg(`Quotas saved: at most ${r.max_runs_per_day || "∞"} run(s)/day and ${r.max_active_runs || "∞"} active run(s).`);
      load();
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Save failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <form className="panel" onSubmit={submit}>
      <h2>Usage limits (quotas)</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Protect this tenant from runaway automation. Exceeding a limit returns HTTP 429
        when starting runs. <strong>0 = no limit.</strong>
        {usageLine ? <> {usageLine}.</> : null}
      </p>
      {msg && <div className="banner" role="status">{msg}</div>}
      <div className="form-grid">
        <Field label="Max runs per day (0 = unlimited)">
          <input type="number" min={0} value={perDay} onChange={(e) => setPerDay(e.target.value)} />
        </Field>
        <Field label="Max active runs at once (0 = unlimited)">
          <input type="number" min={0} value={active} onChange={(e) => setActive(e.target.value)} />
        </Field>
      </div>
      <button type="submit" className="btn" disabled={busy}>
        {busy ? "Saving…" : "Save limits"}
      </button>
    </form>
  );
}

function MfaPanel() {
  const [setup, setSetup] = useState<{ secret: string; otpauth_uri: string } | null>(null);
  const [code, setCode] = useState("");
  const [disablePassword, setDisablePassword] = useState("");
  const [msg, setMsg] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const startSetup = async () => {
    setMsg(null);
    setBusy(true);
    try {
      const s = await api.mfaSetup();
      setSetup(s);
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Setup failed.");
    } finally {
      setBusy(false);
    }
  };

  const confirm = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      await api.mfaConfirm(code.trim());
      setMsg("Two-factor authentication is enabled. You'll be asked for a code at every sign-in.");
      setSetup(null);
      setCode("");
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Confirmation failed.");
    } finally {
      setBusy(false);
    }
  };

  const disable = async (e: FormEvent) => {
    e.preventDefault();
    setMsg(null);
    setBusy(true);
    try {
      await api.mfaDisable(disablePassword);
      setMsg("Two-factor authentication disabled.");
      setDisablePassword("");
    } catch (err) {
      setMsg(err instanceof ApiError ? `Failed: ${err.message} (${err.code})` : "Disable failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel">
      <h2>Two-factor authentication (authenticator app)</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Adds a 6-digit code from your authenticator app (Google/Microsoft Authenticator, 1Password…)
        after your password at sign-in.
      </p>
      {msg && <div className="banner" role="status">{msg}</div>}
      {!setup ? (
        <button type="button" className="btn btn-secondary" onClick={() => void startSetup()} disabled={busy}>
          {busy ? "Preparing…" : "Set up authenticator"}
        </button>
      ) : (
        <form onSubmit={confirm}>
          <Field label="Manual secret key (enter this in your authenticator app)">
            <input readOnly value={setup.secret} className="mono" onFocus={(e) => e.target.select()} />
          </Field>
          <Field label="Or paste this setup link">
            <input readOnly value={setup.otpauth_uri} className="mono" onFocus={(e) => e.target.select()} />
          </Field>
          <Field label="Enter the 6-digit code to enable">
            <input required inputMode="numeric" value={code} onChange={(e) => setCode(e.target.value)} placeholder="123456" />
          </Field>
          <button type="submit" className="btn" disabled={busy}>
            {busy ? "Enabling…" : "Enable two-factor"}
          </button>
        </form>
      )}
      <form onSubmit={disable} style={{ marginTop: 18 }}>
        <Field label="Turn off (confirm with your password)">
          <input type="password" value={disablePassword} onChange={(e) => setDisablePassword(e.target.value)} autoComplete="current-password" />
        </Field>
        <button type="submit" className="btn btn-ghost" disabled={busy || !disablePassword}>
          Disable two-factor
        </button>
      </form>
    </div>
  );
}

function NotificationsPanel() {
  const [items, setItems] = useState<import("../types").NotificationChannel[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [name, setName] = useState("");
  const [kind, setKind] = useState("webhook");
  const [target, setTarget] = useState("");
  const [secret, setSecret] = useState("");
  const [eventsText, setEventsText] = useState("run.completed,run.failed");
  const [formError, setFormError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const load = useCallback(() => {
    api.listNotifications(50, 0)
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);
  usePolling(load, 20000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setBusy(true);
    try {
      await api.createNotification({
        name: name.trim(),
        kind,
        target: target.trim(),
        ...(secret.trim() ? { secret: secret.trim() } : {}),
        events: eventsText.split(",").map((s) => s.trim()).filter(Boolean),
      });
      setName(""); setTarget(""); setSecret("");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="panel">
      <h2>Completion notifications</h2>
      <p className="muted small" style={{ marginTop: 0 }}>
        Get told when runs finish: POST to a webhook, ping a Slack channel, or receive an email.
        Events like <code>run.completed</code>, <code>run.failed</code>, <code>activity.completed</code> —
        empty list means all events.
      </p>
      {formError && <p className="form-error" role="alert">{formError}</p>}
      <form onSubmit={onCreate}>
        <div className="form-grid">
          <Field label="Name">
            <input required value={name} onChange={(e) => setName(e.target.value)} placeholder="e.g. Ops Slack" />
          </Field>
          <Field label="Channel type">
            <select value={kind} onChange={(e) => setKind(e.target.value)}>
              <option value="webhook">Webhook (HTTP POST)</option>
              <option value="slack">Slack (incoming webhook)</option>
              <option value="email">Email</option>
            </select>
          </Field>
          <Field label={kind === "email" ? "Email address" : "Webhook URL"}>
            <input required value={target} onChange={(e) => setTarget(e.target.value)} placeholder={kind === "email" ? "ops@company.com" : "https://hooks.example.com/…"} />
          </Field>
          <Field label="Signing secret (webhook only, optional)">
            <input value={secret} onChange={(e) => setSecret(e.target.value)} placeholder="shared secret" />
          </Field>
          <Field label="Events (comma-separated, empty = all)">
            <input value={eventsText} onChange={(e) => setEventsText(e.target.value)} className="mono" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={busy}>
          {busy ? "Adding…" : "Add channel"}
        </button>
      </form>
      {error && !items ? (
        <ErrorState error={error} onRetry={load} />
      ) : !items ? (
        <Spinner label="Loading channels…" />
      ) : items.length === 0 ? (
        <p className="muted small">No notification channels yet.</p>
      ) : (
        <div className="table-wrap" style={{ marginTop: 14 }}>
          <table className="table">
            <thead><tr><th>Name</th><th>Type</th><th>Target</th><th>Events</th><th>Actions</th></tr></thead>
            <tbody>
              {items.map((c) => (
                <tr key={c.id}>
                  <td><strong>{c.name}</strong></td>
                  <td><StatusBadge status={c.kind.toUpperCase()} /></td>
                  <td className="mono small">{c.target}{c.has_secret ? " (signed)" : ""}</td>
                  <td className="mono small">{c.events.length ? c.events.join(", ") : "all"}</td>
                  <td>
                    <ConfirmButton
                      label="Delete"
                      confirmLabel="Confirm delete"
                      className="btn btn-danger btn-sm"
                      onConfirm={() => { void api.deleteNotification(c.id).then(load); }}
                    />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
