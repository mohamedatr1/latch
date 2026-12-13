import { useEffect, useState, type FormEvent } from "react";
import { useNavigate } from "react-router-dom";
import { api, ApiError } from "../api";
import { useAuth } from "../auth";
import { Field } from "../components";
import { IconLogo } from "../icons";

export default function LoginPage() {
  const { login, bootstrap, refresh } = useAuth();
  const navigate = useNavigate();
  const [mode, setMode] = useState<"login" | "bootstrap">("login");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [oidcEnabled, setOidcEnabled] = useState(false);

  // Deep-link support: /?tenant=demo prefills the slug (e.g. portfolio demo bookmark).
  const [tenantSlug, setTenantSlug] = useState(
    () => new URLSearchParams(window.location.search).get("tenant") ?? "",
  );
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [tenantName, setTenantName] = useState("");

  const [mfaTicket, setMfaTicket] = useState<string | null>(null);
  const [mfaCode, setMfaCode] = useState("");
  const [showReset, setShowReset] = useState(false);
  const [resetSent, setResetSent] = useState(false);

  useEffect(() => {
    api.oidcConfigured().then((c) => setOidcEnabled(c.enabled)).catch(() => setOidcEnabled(false));
  }, []);

  const handle = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    setBusy(true);
    try {
      if (mode === "login") {
        const result = await login(tenantSlug, email, password);
        if (result?.mfaTicket) {
          setMfaTicket(result.mfaTicket);
          setBusy(false);
          return;
        }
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

  const handleMfa = async (e: FormEvent) => {
    e.preventDefault();
    if (!mfaTicket) return;
    setError(null);
    setBusy(true);
    try {
      await api.mfaVerify(mfaTicket, mfaCode.trim()); // server sets the session cookie
      await refresh();
      navigate("/");
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Verification failed.");
    } finally {
      setBusy(false);
    }
  };

  if (mfaTicket) {
    return (
      <div className="login-wrap">
        <div className="login-card">
          <div className="brand" style={{ padding: 0, marginBottom: 6 }}>
            <IconLogo size={26} />
            <span className="brand-name">Latch</span>
          </div>
          <p className="muted" style={{ marginTop: 0 }}>
            Two-factor authentication: enter the 6-digit code from your authenticator app.
          </p>
          {error && (
            <p className="form-error" role="alert">{error}</p>
          )}
          <form onSubmit={handleMfa}>
            <Field label="Verification code">
              <input
                required
                inputMode="numeric"
                autoComplete="one-time-code"
                value={mfaCode}
                onChange={(e) => setMfaCode(e.target.value)}
                placeholder="123456"
              />
            </Field>
            <button type="submit" className="btn btn-block" disabled={busy}>
              {busy ? "Verifying…" : "Verify and sign in"}
            </button>
            <button
              type="button"
              className="btn btn-ghost btn-block"
              style={{ marginTop: 8 }}
              onClick={() => { setMfaTicket(null); setMfaCode(""); setError(null); }}
            >
              Back to sign in
            </button>
          </form>
        </div>
      </div>
    );
  }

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

        {mode === "login" && !showReset && (
          <p style={{ marginTop: 12, marginBottom: 0 }}>
            <button
              type="button"
              className="btn btn-ghost btn-sm"
              onClick={() => { setShowReset(true); setError(null); }}
            >
              Forgot password?
            </button>
          </p>
        )}
        {mode === "login" && showReset && (
          resetSent ? (
            <p role="status" style={{ marginTop: 14 }}>
              If an account exists for that tenant and email, a reset link is on its way.
              Check your inbox (it expires in 30 minutes).
            </p>
          ) : (
            <form
              style={{ marginTop: 14 }}
              onSubmit={(e) => {
                e.preventDefault();
                setError(null);
                api.requestPasswordReset(tenantSlug, email)
                  .then(() => setResetSent(true))
                  .catch(() => setResetSent(true)); // generic response either way
              }}
            >
              <p className="muted small" style={{ marginTop: 0 }}>
                Enter your tenant slug and email above, then request a reset link.
                (Uses the Tenant slug / Email fields from the sign-in form.)
              </p>
              <button type="submit" className="btn btn-secondary btn-block">
                Email me a reset link
              </button>
            </form>
          )
        )}

        {oidcEnabled && mode === "login" && (
          <div style={{ marginTop: 18 }}>
            <div className="muted small" style={{ textAlign: "center", marginBottom: 10 }}>or</div>
            <a
              className="btn btn-secondary btn-block"
              href={api.oidcLoginUrl(tenantSlug.trim() || "default")}
              onClick={(e) => {
                if (!tenantSlug.trim()) {
                  e.preventDefault();
                  setError("Enter your tenant slug above first, then continue with SSO.");
                }
              }}
            >
              Continue with SSO
            </a>
          </div>
        )}

        <p className="muted small" style={{ marginTop: 16, marginBottom: 0 }}>
          Session tokens and API keys are stored server-side hashed. First-run setup is available
          only while no tenant exists.
        </p>
      </div>
    </div>
  );
}
