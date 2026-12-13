import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, expect, test } from "vitest";
import BookModal from "./BookModal";
import EventCard from "./EventCard";

afterEach(cleanup);

const event = {
  id: 1, code: "ROCK-01", name: "Rock Night", venue: "Palace Grounds",
  category: "concert", starts_at: "2099-01-01T10:00:00Z", price: "499.00", seats_available: 2,
};

test("Book button is disabled when sold out", () => {
  render(<EventCard event={{ ...event, seats_available: 0 }} onBook={() => {}} />);
  expect(screen.getByRole("button", { name: "Sold out" }).disabled).toBe(true);
});

test("Book button is disabled once started", () => {
  render(<EventCard event={{ ...event, starts_at: "2000-01-01T00:00:00Z" }} onBook={() => {}} />);
  expect(screen.getByRole("button", { name: "Started" }).disabled).toBe(true);
});

test("stepper stops at the seats left and updates the total", () => {
  render(<BookModal event={event} onClose={() => {}} onConfirm={() => {}} />);
  const more = screen.getByRole("button", { name: "More tickets" });
  fireEvent.click(more);
  fireEvent.click(more);
  expect(screen.getByTestId("total").textContent).toBe("₹998.00");
  expect(more.disabled).toBe(true);
});
