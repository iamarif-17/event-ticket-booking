import { useCallback, useEffect, useState } from "react";
import BookModal from "../components/BookModal";
import EventCard from "../components/EventCard";
import { ErrorNote, field, Input, primary, secondary, Skeletons } from "../components/ui";
import { api } from "../lib/api";

export const CATEGORIES = ["concert", "conference", "sports", "theatre", "other"];
const EMPTY = { name: "", venue: "", category: "", date_from: "", date_to: "", price_min: "", price_max: "" };

// A picked day means that whole day in the visitor's time zone.
function toQuery(filters) {
  const query = { ...filters };
  if (query.date_from) query.date_from = new Date(`${query.date_from}T00:00:00`).toISOString();
  if (query.date_to) query.date_to = new Date(`${query.date_to}T23:59:59`).toISOString();
  return new URLSearchParams(Object.entries(query).filter(([, value]) => value)).toString();
}

export default function EventsPage() {
  const [filters, setFilters] = useState(EMPTY);
  const [events, setEvents] = useState(null);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [selected, setSelected] = useState(null);

  const load = useCallback(async (criteria) => {
    setError("");
    setEvents(null);
    try {
      setEvents(await api(`/events/search?${toQuery(criteria)}`));
    } catch (e) {
      setEvents([]);
      setError(e.message);
    }
  }, []);
  useEffect(() => { load(EMPTY); }, [load]);

  const bind = (key) => ({ value: filters[key], onChange: (e) => setFilters({ ...filters, [key]: e.target.value }) });

  async function book(tickets) {
    await api(`/events/${selected.id}/book`, { method: "POST", body: { tickets } });
    setSelected(null);
    setNotice(`Booked ${tickets} for ${selected.name}. See My Bookings.`);
    load(filters);
  }

  return (
    <div className="space-y-4">
      <h1 className="font-heading text-4xl font-bold">Upcoming events</h1>
      <form className="grid items-end gap-3 sm:grid-cols-2 lg:grid-cols-4" onSubmit={(e) => { e.preventDefault(); load(filters); }}>
        <Input label="Name" {...bind("name")} />
        <Input label="Venue" {...bind("venue")} />
        <label className="block">
          <span className="font-mono text-xs uppercase">Category</span>
          <select className={field} {...bind("category")}>
            <option value="">All</option>
            {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
          </select>
        </label>
        <Input label="From" type="date" {...bind("date_from")} />
        <Input label="To" type="date" {...bind("date_to")} />
        <Input label="Min price" type="number" min="0" {...bind("price_min")} />
        <Input label="Max price" type="number" min="0" {...bind("price_max")} />
        <div className="flex gap-2">
          <button className={primary}>Search</button>
          <button type="button" className={secondary} onClick={() => { setFilters(EMPTY); load(EMPTY); }}>Clear</button>
        </div>
      </form>
      {notice && <p role="status" className="rounded border border-gold bg-white px-3 py-2">{notice}</p>}
      <ErrorNote message={error} />
      {events === null ? <Skeletons /> : (
        <div className="grid gap-4 md:grid-cols-2">
          {events.map((event) => <EventCard key={event.id} event={event} onBook={setSelected} />)}
          {!events.length && !error && <p>No events match your search.</p>}
        </div>
      )}
      {selected && <BookModal event={selected} onClose={() => { setSelected(null); load(filters); }} onConfirm={book} />}
    </div>
  );
}
