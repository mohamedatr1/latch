import type { ReactNode } from "react";
import { Navigate, Route, Routes, useLocation } from "react-router-dom";
import { useAuth } from "./auth";
import { Layout, Spinner } from "./components";
import LoginPage from "./pages/Login";
import ResetPasswordPage from "./pages/ResetPassword";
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
  const location = useLocation();
  if (loading) return <Spinner label="Restoring your session…" />;
  if (!me) {
    // Preserve ?tenant= deep-links (e.g. /?tenant=demo) through the redirect.
    const tenant = new URLSearchParams(location.search).get("tenant");
    const to = tenant ? `/login?tenant=${encodeURIComponent(tenant)}` : "/login";
    return <Navigate to={to} replace />;
  }
  return <>{children}</>;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/reset-password" element={<ResetPasswordPage />} />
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
