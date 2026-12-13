from datetime import UTC, datetime, timedelta
from decimal import Decimal

import pytest
from sqlalchemy import select

from tests.conftest import event_payload, future

EVENTS = "/api/events"


def book(client, headers, event, tickets):
    return client.post(
        f"{EVENTS}/{event['id']}/book", json={"tickets": tickets}, headers=headers
    )


def seats_left(client, headers):
    return client.get(EVENTS, headers=headers).json()[0]["seats_available"]


def test_booking_stores_a_record_and_takes_seats(
    client, user_headers, admin_headers, make_event, db_session
):
    from app.models.booking import Booking
    from app.models.user import User

    event = make_event()

    response = book(client, user_headers, event, 2)

    assert response.status_code == 201
    assert seats_left(client, user_headers) == 8
    later_price = event_payload(price="999.00")
    del later_price["seats_available"]
    client.put(f"{EVENTS}/{event['id']}", json=later_price, headers=admin_headers)
    booking = db_session.scalars(select(Booking)).one()
    user = db_session.scalars(select(User).filter_by(email="asha@example.com")).one()
    assert (booking.user_id, booking.event_id) == (user.id, event["id"])
    assert booking.tickets == 2
    assert booking.total_price == Decimal("998.00")  # price at booking time
    assert booking.status == "confirmed"
    assert booking.booked_at


@pytest.mark.parametrize("tickets", [0, -1, 1.5, "2", True, None])
def test_invalid_ticket_count_is_rejected(client, user_headers, make_event, tickets):
    response = book(client, user_headers, make_event(), tickets)

    assert response.status_code == 422
    assert seats_left(client, user_headers) == 10


def test_overbooking_returns_409(client, user_headers, make_event):
    response = book(client, user_headers, make_event(), 11)

    assert response.status_code == 409
    assert response.json()["detail"] == "Not enough seats available"


def test_two_buyers_cannot_take_the_last_seat(
    client, user_headers, make_event, db_session, pause_after_read, run_twice
):
    from app.core.clock import utc_now
    from app.models.user import User
    from app.repositories.booking_repository import BookingRepository
    from app.repositories.event_repository import EventRepository
    from app.services.booking_service import BookingService

    event = make_event(seats_available=1)
    user = db_session.scalars(select(User).filter_by(email="asha@example.com")).one()
    pause_after_read(EventRepository)

    results = run_twice(
        lambda s: BookingService(
            EventRepository(s), BookingRepository(s), utc_now
        ).book(user.id, event["id"], 1)
    )

    assert results == ["NotEnoughSeats", "ok"]


def test_event_with_bookings_cannot_be_deleted(
    client, user_headers, admin_headers, make_event
):
    event = make_event()
    book(client, user_headers, event, 1)

    response = client.delete(f"{EVENTS}/{event['id']}", headers=admin_headers)

    assert response.status_code == 409


def test_users_see_only_their_own_bookings(
    client, user_headers, login_as, make_event
):
    event = make_event()
    book(client, user_headers, event, 2)
    book(client, login_as("ravi@example.com"), event, 1)

    response = client.get("/api/bookings/me", headers=user_headers)

    assert [b["tickets"] for b in response.json()] == [2]
    assert response.json()[0]["event"]["name"] == "Rock Night"
