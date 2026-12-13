import { useEffect, useState } from "react";
import { when } from "../components/EventCard";
import { ErrorNote, field, Input, primary, secondary, Skeletons } from "../components/ui";
import { api } from "../lib/api";
import { CATEGORIES } from "./EventsPage";

const EMPTY = { code: "", name: "", venue: "", category: "concert", starts_at: "", price: "", seats_available: "" };

// <input type="datetime-local"> wants local time without an offset.
const toLocal = (iso) => {
  const date = new Date(iso);
  return new Date(date - date.getTimezoneOffset() * 60000).toISOString().slice(0, 16);
};

export default function AdminPage() {
  const [events, setEvents] = useState(null);
  const [form, setForm] = useState(EMPTY);
  const [editing, setEditing] = useState(null);
  const [deleting, setDeleting] = useState(null);
  const [seats, setSeats] = useState({});
  const [error, setError] = useState("");

  const load = () => api("/events").then(setEvents).catch((e) => { setEvents([]); setError(e.message); });
  useEffect(() => { load(); }, []);

  async function run(action) {
    setError("");
    try {
      await action();
      await load();
      return true;
    } catch (e) {
      setError(e.message);
      return false;
    }
  }

  const reset = () => { setForm(EMPTY); setEditing(null); };

  async function save(e) {
    e.preventDefault();
    const { seats_available, ...details } = form;
    details.starts_at = new Date(form.starts_at).toISOString();
    const ok = await run(() =>
      editing
        ? api(`/events/${editing}`, { method: "PUT", body: details })
        : api("/events", { method: "POST", body: { ...details, seats_available: Number(seats_available) } }),
    );
    if (ok) reset();
  }

  function edit(event) {
    const { id, seats_available, ...details } = event;
    setEditing(id);
    setForm({ ...details, starts_at: toLocal(event.starts_at), seats_available: "" });
    window.scrollTo(0, 0);
  }

  const bind = (key) => ({ required: true, value: form[key], onChange: (e) => setForm({ ...form, [key]: e.target.value }) });

  return (
    <div className="space-y-4">
      <h1 className="font-heading text-4xl font-bold">{editing ? "Edit event" : "Add event"}</h1>
      <form onSubmit={save} className="grid items-end gap-3 rounded-lg border border-gold bg-white p-4 sm:grid-cols-2">
        <Input label="Event code" {...bind("code")} />
        <Input label="Name" {...bind("name")} />
        <Input label="Venue" {...bind("venue")} />
        <label className="block">
          <span className="font-mono text-xs uppercase">Category</span>
          <select className={field} {...bind("category")}>{CATEGORIES.map((c) => <option key={c}>{c}</option>)}</select>
        </label>
        <Input label="Starts at" type="datetime-local" {...bind("starts_at")} />
        <Input label="Price (₹)" type="number" min="0" step="0.01" {...bind("price")} />
        {!editing && <Input label="Seats" type="number" min="0" step="1" {...bind("seats_available")} />}
        <div className="flex gap-2">
          <button className={primary}>{editing ? "Save changes" : "Add event"}</button>
          {editing && <button type="button" className={secondary} onClick={reset}>Stop editing</button>}
        </div>
      </form>
      <ErrorNote message={error} />
      {events === null ? <Skeletons /> : events.map((event) => (
        <article key={event.id} className="flex flex-wrap items-center gap-3 rounded-lg border border-ink/20 bg-white p-4">
          <div className="mr-auto">
            <h2 className="font-heading text-2xl font-bold">{event.name}</h2>
            <p className="font-mono text-xs">{event.code} · {when(event.starts_at)} · ₹{event.price} · {event.seats_available} left</p>
          </div>
          <form className="flex gap-2" onSubmit={async (e) => {
            e.preventDefault();
            const ok = await run(() => api(`/events/${event.id}/add-seats`, { method: "POST", body: { seats: Number(seats[event.id]) } }));
            if (ok) setSeats({ ...seats, [event.id]: "" });
          }}>
            <input aria-label={`Seats to add to ${event.name}`} className={`${field} !w-24`} type="number" min="1" step="1" required value={seats[event.id] ?? ""} onChange={(e) => setSeats({ ...seats, [event.id]: e.target.value })} />
            <button className={secondary}>Add seats</button>
          </form>
          <button className={secondary} onClick={() => edit(event)}>Edit</button>
          {deleting === event.id ? (
            <button className="rounded bg-red-800 px-4 py-2 text-white" onClick={() => { setDeleting(null); run(() => api(`/events/${event.id}`, { method: "DELETE" })); }}>Confirm delete</button>
          ) : (
            <button className={secondary} onClick={() => setDeleting(event.id)}>Delete</button>
          )}
        </article>
      ))}
    </div>
  );
}
