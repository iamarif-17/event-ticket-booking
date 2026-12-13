import { useCallback, useEffect, useState } from "react";
import { Navigate, NavLink, Route, Routes } from "react-router-dom";
import { secondary } from "./components/ui";
import { api, token } from "./lib/api";
import AdminPage from "./pages/AdminPage";
import AuthPage from "./pages/AuthPage";
import BookingsPage from "./pages/BookingsPage";
import EventsPage from "./pages/EventsPage";

const link = ({ isActive }) =>
  `border-b-2 pb-1 ${isActive ? "border-gold text-gold" : "border-transparent"}`;

export default function App() {
  const [user, setUser] = useState(null);
  const [checking, setChecking] = useState(Boolean(token.get()));

  const loadUser = useCallback(
    () => api("/auth/me").then(setUser).finally(() => setChecking(false)),
    [],
  );
  useEffect(() => {
    if (token.get()) loadUser().catch(() => {});
  }, [loadUser]);

  function signOut() {
    token.clear();
    setUser(null);
  }

  return (
    <div className="min-h-screen bg-cream font-body text-ink">
      <header className="bg-ink text-cream">
        <nav className="mx-auto flex max-w-5xl flex-wrap items-center gap-4 p-4">
          <span className="mr-auto font-heading text-2xl font-bold text-gold">Box Office</span>
          {user && (
            <>
              <NavLink to="/" className={link} end>Events</NavLink>
              <NavLink to="/bookings" className={link}>My Bookings</NavLink>
              {user.role === "admin" && <NavLink to="/admin" className={link}>Admin</NavLink>}
              <button onClick={signOut} className="rounded border border-gold px-3 py-1 text-sm">Sign out</button>
            </>
          )}
        </nav>
      </header>
      <main className="mx-auto max-w-5xl p-4">
        {checking ? null : user ? (
          <Routes>
            <Route path="/" element={<EventsPage />} />
            <Route path="/bookings" element={<BookingsPage />} />
            {user.role === "admin" && <Route path="/admin" element={<AdminPage />} />}
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        ) : (
          <Routes>
            <Route path="/register" element={<AuthPage mode="register" onSignedIn={loadUser} />} />
            <Route path="/login" element={<AuthPage mode="login" onSignedIn={loadUser} />} />
            <Route path="*" element={<Navigate to="/login" replace />} />
          </Routes>
        )}
      </main>
    </div>
  );
}
