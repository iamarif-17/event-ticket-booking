import { useState } from "react";
import { clampTickets, total } from "../lib/rules";
import { ErrorNote, primary, secondary } from "./ui";

export default function BookModal({ event, onClose, onConfirm }) {
  const [tickets, setTickets] = useState(1);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const seats = event.seats_available;
  const step = (by) => setTickets((n) => clampTickets(n + by, seats));

  async function confirm() {
    setBusy(true);
    setError("");
    try {
      await onConfirm(tickets);
    } catch (e) {
      setError(e.message);
      setBusy(false);
    }
  }

  return (
    <div className="fixed inset-0 z-10 flex items-center justify-center bg-ink/60 p-4">
      <div role="dialog" aria-label={`Book ${event.name}`} className="w-full max-w-sm space-y-4 rounded-lg border-2 border-gold bg-cream p-6">
        <h2 className="font-heading text-3xl font-bold">{event.name}</h2>
        <div className="flex items-center justify-center gap-6">
          <button aria-label="Fewer tickets" className={secondary} disabled={tickets <= 1} onClick={() => step(-1)}>−</button>
          <span className="font-mono text-2xl">{tickets}</span>
          <button aria-label="More tickets" className={secondary} disabled={tickets >= seats} onClick={() => step(1)}>+</button>
        </div>
        <p className="text-center font-mono">
          Total <span data-testid="total">₹{total(event.price, tickets)}</span>
        </p>
        <ErrorNote message={error} />
        <div className="flex justify-end gap-2">
          <button className={secondary} onClick={onClose}>Close</button>
          <button className={primary} disabled={busy} onClick={confirm}>
            {busy ? "Booking…" : "Confirm booking"}
          </button>
        </div>
      </div>
    </div>
  );
}
