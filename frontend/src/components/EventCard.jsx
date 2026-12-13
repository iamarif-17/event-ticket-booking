import { bookingState } from "../lib/rules";

export const when = (iso) =>
  new Date(iso).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });

const LABELS = { open: "Book", soldout: "Sold out", started: "Started" };

export default function EventCard({ event, onBook }) {
  const state = bookingState(event);
  return (
    <article
      className={`flex overflow-hidden rounded-lg border bg-white transition hover:-translate-y-0.5 hover:shadow-lg ${
        state === "open" ? "border-gold" : "border-ink/20 opacity-70"
      }`}
    >
      <div className="flex-1 p-4">
        <p className="font-mono text-xs uppercase">{event.category} · {event.code}</p>
        <h2 className="font-heading text-3xl font-bold">{event.name}</h2>
        <p>{event.venue}</p>
        <p className="mt-2 font-mono text-xs">{when(event.starts_at)}</p>
      </div>
      {/* ticket stub */}
      <div className="flex w-32 flex-col items-center justify-center gap-2 border-l-2 border-dashed border-gold p-3">
        <p className="font-mono">₹{event.price}</p>
        <p className="font-mono text-xs">{event.seats_available} left</p>
        <button
          className="w-full rounded bg-ink px-2 py-2 text-sm text-gold transition hover:opacity-90 disabled:cursor-not-allowed disabled:bg-ink/10 disabled:text-ink"
          disabled={state !== "open"}
          onClick={() => onBook(event)}
        >
          {LABELS[state]}
        </button>
      </div>
    </article>
  );
}
