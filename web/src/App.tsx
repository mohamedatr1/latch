import { useEffect, type ReactNode } from "react";
import { Navigate, Route, Routes, useNavigate, useSearchParams } from "react-router-dom";
import { setToken } from "./api";
import { useAuth } from "./auth";
import { Layout, Spinner } from "./components";
import LoginPage from "./pages/Login";
import OverviewPage from "./pages/Overview";
import DefinitionsPage from "./pages/Definitions";
import RunsPage from "./pages/Runs";
import SchedulesPage from "./pages/Schedules";
import ApprovalsPage from "./pages/Approvals";
import PlatformPage from "./pages/Platform";
import RunDetailPage from "./pages/RunDetail";
import { DeadLetterPage, QueuePage, WorkersPage } from "./pages/Ops";
import { CredentialsPage, HealthPage, SettingsPage } from "./pages/Admin";

function RequireAuth({ children }: { children: ReactNode }) {
  const { me, loading } = useAuth();
  if (loading) return <Spinner label="Restoring your session…" />;
  if (!me) return <Navigate to="/login" replace />;
  return <>{children}</>;
}

function AuthCallbackPage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const { refresh } = useAuth();
  useEffect(() => {
    const token = params.get("token");
    if (token) {
      setToken(token);
      void refresh().then(() => navigate("/", { replace: true }));
    } else {
      navigate("/login", { replace: true });
    }
  }, [params, navigate, refresh]);
  return <Spinner label="Signing you in…" />;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/auth/callback" element={<AuthCallbackPage />} />
      <Route
        element={
          <RequireAuth>
            <Layout />
          </RequireAuth>
        }
      >
        <Route index element={<OverviewPage />} />
        <Route path="definitions" element={<DefinitionsPage />} />
        <Route path="runs" element={<RunsPage />} />
        <Route path="runs/:id" element={<RunDetailPage />} />
        <Route path="schedules" element={<SchedulesPage />} />
        <Route path="approvals" element={<ApprovalsPage />} />
        <Route path="platform" element={<PlatformPage />} />
        <Route path="workers" element={<WorkersPage />} />
        <Route path="queue" element={<QueuePage />} />
        <Route path="dead-letter" element={<DeadLetterPage />} />
        <Route path="credentials" element={<CredentialsPage />} />
        <Route path="health" element={<HealthPage />} />
        <Route path="settings" element={<SettingsPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
