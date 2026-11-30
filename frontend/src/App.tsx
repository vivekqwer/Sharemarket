import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./auth";
import Layout from "./components/Layout";
import { Login, Register } from "./pages/AuthPages";
import Dashboard from "./pages/Dashboard";
import Signals from "./pages/Signals";
import Stock from "./pages/Stock";
import News from "./pages/News";
import Watchlist from "./pages/Watchlist";
import Admin from "./pages/Admin";
import Knowledge from "./pages/Knowledge";
import Picks from "./pages/Picks";
import TrackRecord from "./pages/TrackRecord";
import { ReactNode } from "react";

function Protected({ children, admin }: { children: ReactNode; admin?: boolean }) {
  const { user, loading } = useAuth();
  if (loading) return <div className="center muted">Loading…</div>;
  if (!user) return <Navigate to="/login" replace />;
  if (admin && user.role !== "admin") return <Navigate to="/" replace />;
  return <Layout>{children}</Layout>;
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/" element={<Protected><Dashboard /></Protected>} />
      <Route path="/picks" element={<Protected><Picks /></Protected>} />
      <Route path="/track-record" element={<Protected><TrackRecord /></Protected>} />
      <Route path="/signals" element={<Protected><Signals /></Protected>} />
      <Route path="/stock/:ticker" element={<Protected><Stock /></Protected>} />
      <Route path="/news" element={<Protected><News /></Protected>} />
      <Route path="/watchlist" element={<Protected><Watchlist /></Protected>} />
      <Route path="/knowledge" element={<Protected><Knowledge /></Protected>} />
      <Route path="/admin" element={<Protected admin><Admin /></Protected>} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
