import { useCallback, useState, type FormEvent } from "react";
import { api, ApiError } from "../api";
import { ConfirmButton, EmptyState, ErrorState, Field, fmtDate, Spinner, StatusBadge, usePolling } from "../components";
import type { TenantSummary } from "../types";

export default function PlatformPage() {
  const [items, setItems] = useState<TenantSummary[] | null>(null);
  const [error, setError] = useState<unknown>(null);
  const [notice, setNotice] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);

  const [name, setName] = useState("");
  const [slug, setSlug] = useState("");
  const [adminEmail, setAdminEmail] = useState("");
  const [adminPassword, setAdminPassword] = useState("");
  const [formError, setFormError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);
  const [quotaDrafts, setQuotaDrafts] = useState<Record<string, { perDay: string; active: string }>>({});

  const load = useCallback(() => {
    api.listPlatformTenants()
      .then((p) => { setItems(p.items); setError(null); })
      .catch(setError);
  }, []);

  usePolling(load, 20000);

  const onCreate = async (e: FormEvent) => {
    e.preventDefault();
    setFormError(null);
    setNotice(null);
    setCreating(true);
    try {
      const t = await api.createPlatformTenant({
        name: name.trim(), slug: slug.trim(), admin_email: adminEmail.trim(), admin_password: adminPassword,
      });
      setNotice(`Tenant ${t.slug} created with admin ${adminEmail.trim()}.`);
      setName(""); setSlug(""); setAdminEmail(""); setAdminPassword("");
      load();
    } catch (err) {
      setFormError(err instanceof ApiError ? `${err.message} (${err.code})` : "Create failed.");
    } finally {
      setCreating(false);
    }
  };

  const act = async (fn: () => Promise<unknown>, msg: string) => {
    setActionError(null);
    try {
      await fn();
      setNotice(msg);
      load();
    } catch (err) {
      setActionError(err instanceof ApiError ? `${err.message} (${err.code})` : "Action failed.");
    }
  };

  if (error && !items) return <ErrorState error={error} onRetry={load} />;

  return (
    <div>
      <h1>Platform tenants</h1>
      <p className="subtitle">Super-admin view across every tenant on this deployment. Changes here apply platform-wide.</p>
      {notice && <div className="banner" role="status">{notice}</div>}
      {actionError && <div className="banner banner-error" role="alert">{actionError}</div>}

      <form className="panel" onSubmit={onCreate}>
        <h2>New tenant</h2>
        {formError && <p className="form-error" role="alert">{formError}</p>}
        <div className="form-grid">
          <Field label="Tenant name">
            <input required value={name} onChange={(e) => setName(e.target.value)} />
          </Field>
          <Field label="Tenant slug">
            <input required value={slug} onChange={(e) => setSlug(e.target.value)} pattern="[a-z0-9][a-z0-9_-]*" />
          </Field>
          <Field label="Admin email">
            <input required type="email" value={adminEmail} onChange={(e) => setAdminEmail(e.target.value)} />
          </Field>
          <Field label="Admin password">
            <input required type="password" minLength={8} value={adminPassword} onChange={(e) => setAdminPassword(e.target.value)} autoComplete="new-password" />
          </Field>
        </div>
        <button type="submit" className="btn" disabled={creating}>
          {creating ? "Creating…" : "Create tenant"}
        </button>
      </form>

      {!items ? (
        <Spinner label="Loading tenants…" />
      ) : items.length === 0 ? (
        <EmptyState message="No tenants yet." />
      ) : (
        <div className="panel table-wrap" style={{ padding: 0 }}>
          <table className="table">
            <thead>
              <tr><th>Tenant</th><th>Status</th><th>Users</th><th>Runs</th><th>Limits (runs/day · active)</th><th>Created</th><th>Actions</th></tr>
            </thead>
            <tbody>
              {items.map((t) => {
                const draft = quotaDrafts[t.id] ?? { perDay: String(t.max_runs_per_day), active: String(t.max_active_runs) };
                return (
                  <tr key={t.id}>
                    <td>
                      <strong>{t.name}</strong>
                      <div className="muted small mono">{t.slug}</div>
                    </td>
                    <td><StatusBadge status={t.suspended ? "CANCELLED" : "ACTIVE"} />{t.suspended ? <span className="muted small"> suspended</span> : null}</td>
                    <td>{t.user_count}</td>
                    <td>{t.run_count}</td>
                    <td>
                      <span className="row" style={{ flexWrap: "nowrap" }}>
                        <input
                          aria-label={`Max runs per day for ${t.slug}`}
                          type="number" min={0} style={{ width: 76 }}
                          value={draft.perDay}
                          onChange={(e) => setQuotaDrafts((d) => ({ ...d, [t.id]: { ...draft, perDay: e.target.value } }))}
                        />
                        <span className="muted">/</span>
                        <input
                          aria-label={`Max active runs for ${t.slug}`}
                          type="number" min={0} style={{ width: 76 }}
                          value={draft.active}
                          onChange={(e) => setQuotaDrafts((d) => ({ ...d, [t.id]: { ...draft, active: e.target.value } }))}
                        />
                        <button
                          type="button"
                          className="btn btn-secondary btn-sm"
                          onClick={() => void act(() => api.setPlatformQuotas(t.id, {
                            max_runs_per_day: Number(draft.perDay) || 0,
                            max_active_runs: Number(draft.active) || 0,
                          }), `Limits updated for ${t.slug}.`)}
                        >
                          Save
                        </button>
                      </span>
                    </td>
                    <td>{fmtDate(t.created_at)}</td>
                    <td>
                      {t.suspended ? (
                        <button type="button" className="btn btn-secondary btn-sm" onClick={() => void act(() => api.setTenantSuspended(t.id, false), `${t.slug} resumed.`)}>
                          Resume
                        </button>
                      ) : (
                        <ConfirmButton
                          label="Suspend"
                          confirmLabel="Confirm suspend"
                          className="btn btn-danger btn-sm"
                          onConfirm={() => void act(() => api.setTenantSuspended(t.id, true), `${t.slug} suspended — its users can no longer sign in.`)}
                        />
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
