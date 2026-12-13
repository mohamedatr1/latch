import { useEffect, useState, type FormEvent } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { api, ApiError } from "../api";
import { Field } from "../components";
import { IconLogo } from "../icons";

export default function ResetPasswordPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const [token] = useState(() => params.get("token") ?? "");
  const [newPassword, setNewPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [done, setDone] = useState(false);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    // Scrub the one-time token from the address bar immediately.
    if (token) window.history.replaceState({}, "", "/reset-password");
  }, [token]);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    setError(null);
    if (newPassword !== confirm) {
      setError("New password and confirmation do not match.");
      return;
    }
    setBusy(true);
    try {
      await api.confirmPasswordReset(token, newPassword);
      setDone(true);
    } catch (err) {
      setError(err instanceof ApiError ? `${err.message} (${err.code})` : "Reset failed.");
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
        {done ? (
          <>
            <h1>Password updated</h1>
            <p className="muted">Your password has been reset and all other sessions were signed out.</p>
            <button type="button" className="btn btn-block" onClick={() => navigate("/login")}>
              Back to sign in
            </button>
          </>
        ) : (
          <>
            <h1>Reset your password</h1>
            <p className="muted">Choose a new password for your account.</p>
            {error && <p className="form-error" role="alert">{error}</p>}
            {!token && <p className="form-error" role="alert">This link is missing its reset token. Request a new one from the sign-in page.</p>}
            <form onSubmit={submit}>
              <Field label="New password">
                <input required type="password" minLength={8} value={newPassword} onChange={(e) => setNewPassword(e.target.value)} autoComplete="new-password" />
              </Field>
              <Field label="Confirm new password">
                <input required type="password" minLength={8} value={confirm} onChange={(e) => setConfirm(e.target.value)} autoComplete="new-password" />
              </Field>
              <button type="submit" className="btn btn-block" disabled={busy || !token}>
                {busy ? "Resetting…" : "Set new password"}
              </button>
            </form>
          </>
        )}
      </div>
    </div>
  );
}
