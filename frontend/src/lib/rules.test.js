import { describe, expect, test } from "vitest";
import { bookingState, clampTickets, errorMessage, total } from "./rules";

const now = new Date("2030-01-01T10:00:00Z");
const event = (over) => ({ starts_at: "2030-01-02T10:00:00Z", seats_available: 5, ...over });

describe("booking rules in the UI", () => {
  test("knows open, sold out and started events", () => {
    expect(bookingState(event(), now)).toBe("open");
    expect(bookingState(event({ seats_available: 0 }), now)).toBe("soldout");
    expect(bookingState(event({ starts_at: now.toISOString() }), now)).toBe("started");
  });
  test("keeps the stepper within 1 and the seats left", () => {
    expect([clampTickets(0, 5), clampTickets(3, 5), clampTickets(9, 5)]).toEqual([1, 3, 5]);
  });
  test("totals money without float drift", () => {
    expect(total("0.10", 3)).toBe("0.30");
  });
  test("turns API errors into readable text", () => {
    expect(errorMessage("Not enough seats available")).toBe("Not enough seats available");
    expect(errorMessage([{ loc: ["body", "price"], msg: "Too low" }])).toBe("price: Too low");
    expect(errorMessage(undefined)).toBe("Something went wrong. Please try again.");
  });
});
