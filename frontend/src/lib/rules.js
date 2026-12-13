// Display helpers only. The server enforces every business rule.
export function bookingState(event, now = new Date()) {
  if (new Date(event.starts_at) <= now) return "started";
  return event.seats_available === 0 ? "soldout" : "open";
}

export const clampTickets = (value, seats) => Math.min(Math.max(value, 1), seats);

export const total = (price, tickets) =>
  ((Math.round(Number(price) * 100) * tickets) / 100).toFixed(2);

export function errorMessage(detail) {
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail))
    return detail
      .map((e) => [e.loc?.[1], e.msg].filter(Boolean).join(": "))
      .join(". ");
  return "Something went wrong. Please try again.";
}
