import { useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { ApiError } from "../api";
import { useAuth } from "../auth";
import { Field } from "../components";
import { IconLogo } from "../icons";

export default function LoginPage() {
  const { login, bootstrap } = useAuth();
  const navigate = useNavigate();
  const [mode, setMode] = useState<"login" | "bootstrap">("login");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const [tenantSlug, setTenantSlug] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [tenantName, setTenantName] = useState("");

  const handle = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    setBusy(true);
    try {
      if (mode === "login") {
        await login(tenantSlug, email, password);
      } else {
        await bootstrap({ tenant_name: tenantName, tenant_slug: tenantSlug, admin_email: email, password });
      }
      navigate("/");
    } catch (err) {
      if (err instanceof ApiError && err.code === "BOOTSTRAP_CLOSED") {
        setError("Bootstrap is closed — a tenant already exists. Switch to Sign in.");
        setMode("login");
      } else if (err instanceof ApiError) {
        setError(`${err.message} (${err.code})`);
      } else {
        setError("Sign-in failed. Please try again.");
      }
    } finally {
      setBusy(false);
    }
  };

  return (
    <div className="login-wrap">
      <div className="login-card">
        <div className="brand" style={{ padding: 0, marginBottom: 6 }}>
          <IconLogo size={26} />
          <span className="brand-name">Latch</span>
        </div>
        <p className="muted" style={{ marginTop: 0 }}>
          Durable workflow operations. Sign in with your tenant credentials.
        </p>
        <div className="tabs" role="tablist" aria-label="Authentication">
          <button
            type="button"
            role="tab"
            aria-selected={mode === "login"}
            className={`tab-btn${mode === "login" ? " active" : ""}`}
            onClick={() => { setMode("login"); setError(null); }}
          >
            Sign in
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={mode === "bootstrap"}
            className={`tab-btn${mode === "bootstrap" ? " active" : ""}`}
            onClick={() => { setMode("bootstrap"); setError(null); }}
          >
            First-run setup
          </button>
        </div>
        {error && (
          <p className="form-error" role="alert">
            {error}
          </p>
        )}
        <form onSubmit={handle}>
          {mode === "bootstrap" && (
            <>
              <Field label="Tenant name">
                <input required value={tenantName} onChange={(e) => setTenantName(e.target.value)} autoComplete="organization" placeholder="Acme Inc" />
              </Field>
              <Field label="Tenant slug">
                <input required value={tenantSlug} onChange={(e) => setTenantSlug(e.target.value)} autoComplete="off" placeholder="acme" pattern="[a-z0-9][a-z0-9_-]*" title="Lowercase letters, digits, hyphens and underscores" />
              </Field>
              <Field label="Admin email">
                <input required type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" />
              </Field>
            </>
          )}
          {mode === "login" && (
            <>
              <Field label="Tenant slug">
                <input required value={tenantSlug} onChange={(e) => setTenantSlug(e.target.value)} autoComplete="off" />
              </Field>
              <Field label="Email">
                <input required type="email" value={email} onChange={(e) => setEmail(e.target.value)} autoComplete="email" />
              </Field>
            </>
          )}
          <Field label="Password">
            <input required type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete={mode === "login" ? "current-password" : "new-password"} minLength={8} />
          </Field>
          <button type="submit" className="btn btn-block" disabled={busy}>
            {busy ? "Please wait…" : mode === "login" ? "Sign in" : "Create tenant & admin"}
          </button>
        </form>
        <p className="muted small" style={{ marginTop: 16, marginBottom: 0 }}>
          Session tokens and API keys are stored server-side hashed. First-run setup is available
          only while no tenant exists.
        </p>
      </div>
    </div>
  );
}
