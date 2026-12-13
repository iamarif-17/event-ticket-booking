"""Booking rules against in-memory fakes: no database, no HTTP."""

from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest

NOW = datetime(2030, 1, 1, tzinfo=UTC)


class FakeEvents:
    def __init__(self, event):
        self.event = event

    def get_for_update(self, event_id):
        return self.event if event_id == 1 else None


class FakeBookings:
    def __init__(self):
        self.saved = []

    def add(self, booking):
        self.saved.append(booking)
        return booking


def make_service(seats=3, starts_at=NOW + timedelta(days=1)):
    from app.models.event import Event
    from app.services.booking_service import BookingService

    event = Event(seats_available=seats, price=Decimal("100"), starts_at=starts_at)
    bookings = FakeBookings()
    service = BookingService(FakeEvents(event), bookings, lambda: NOW)
    return service, event, bookings


def test_cannot_book_more_than_available():
    from app.domain.errors import NotEnoughSeats

    service, event, bookings = make_service(seats=3)

    with pytest.raises(NotEnoughSeats):
        service.book(user_id=1, event_id=1, tickets=4)
    assert event.seats_available == 3
    assert bookings.saved == []


def test_can_book_every_remaining_seat():
    service, event, _ = make_service(seats=3)

    service.book(user_id=1, event_id=1, tickets=3)

    assert event.seats_available == 0


@pytest.mark.parametrize("starts_at", [NOW, NOW - timedelta(seconds=1)])
def test_cannot_book_once_the_event_has_started(starts_at):
    from app.domain.errors import EventAlreadyStarted

    service, event, _ = make_service(starts_at=starts_at)

    with pytest.raises(EventAlreadyStarted):
        service.book(user_id=1, event_id=1, tickets=1)
    assert event.seats_available == 3


def test_unknown_event_cannot_be_booked():
    from app.domain.errors import EventNotFound

    service, _, _ = make_service()

    with pytest.raises(EventNotFound):
        service.book(user_id=1, event_id=99, tickets=1)
