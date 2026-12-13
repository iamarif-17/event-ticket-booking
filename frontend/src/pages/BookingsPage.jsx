import { useEffect, useState } from "react";
import { when } from "../components/EventCard";
import { ErrorNote, secondary, Skeletons } from "../components/ui";
import { api } from "../lib/api";

export default function BookingsPage() {
  const [bookings, setBookings] = useState(null);
  const [error, setError] = useState("");

  const load = () =>
    api("/bookings/me").then(setBookings).catch((e) => { setBookings([]); setError(e.message); });
  useEffect(() => { load(); }, []);

  async function cancel(id) {
    setError("");
    try {
      await api(`/bookings/${id}/cancel`, { method: "POST" });
    } catch (e) {
      setError(e.message);
    }
    load();
  }

  return (
    <div className="space-y-4">
      <h1 className="font-heading text-4xl font-bold">My bookings</h1>
      <ErrorNote message={error} />
      {bookings === null ? <Skeletons /> : bookings.map((b) => (
        <article key={b.id} className="flex flex-wrap items-center justify-between gap-3 rounded-lg border border-gold bg-white p-4">
          <div>
            <h2 className="font-heading text-2xl font-bold">{b.event.name}</h2>
            <p>{b.event.venue}</p>
            <p className="font-mono text-xs">{when(b.event.starts_at)} · {b.tickets} ticket(s) · ₹{b.total_price}</p>
            <p className="font-mono text-xs">Booked {when(b.booked_at)}</p>
          </div>
          <div className="flex items-center gap-3">
            <span className="rounded border border-ink/30 px-2 py-1 font-mono text-xs uppercase">{b.status}</span>
            {b.can_cancel && <button className={secondary} onClick={() => cancel(b.id)}>Cancel</button>}
          </div>
        </article>
      ))}
      {bookings?.length === 0 && !error && <p>You have no bookings yet.</p>}
    </div>
  );
}
