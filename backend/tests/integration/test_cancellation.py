from datetime import UTC, datetime, timedelta

from tests.conftest import future

EVENTS = "/api/events"


def booking_for(client, headers, event, tickets=2):
    return client.post(
        f"{EVENTS}/{event['id']}/book", json={"tickets": tickets}, headers=headers
    ).json()


def cancel(client, headers, booking_id):
    return client.post(f"/api/bookings/{booking_id}/cancel", headers=headers)


def seats_left(client, headers):
    return client.get(EVENTS, headers=headers).json()[0]["seats_available"]


def test_owner_cancels_and_seats_return(client, user_headers, make_event):
    booking = booking_for(client, user_headers, make_event())

    response = cancel(client, user_headers, booking["id"])

    assert response.status_code == 200
    assert response.json()["status"] == "cancelled"
    assert seats_left(client, user_headers) == 10


def test_only_the_owner_can_cancel(
    client, user_headers, admin_headers, login_as, make_event
):
    booking = booking_for(client, user_headers, make_event())

    other = cancel(client, login_as("ravi@example.com"), booking["id"])
    admin = cancel(client, admin_headers, booking["id"])

    assert other.status_code == admin.status_code == 403
    assert seats_left(client, user_headers) == 8


def test_unknown_booking_is_404(client, user_headers):
    assert cancel(client, user_headers, 999).status_code == 404


def test_cannot_cancel_twice(client, user_headers, make_event):
    booking = booking_for(client, user_headers, make_event())
    cancel(client, user_headers, booking["id"])

    response = cancel(client, user_headers, booking["id"])

    assert response.status_code == 409
    assert seats_left(client, user_headers) == 10


def test_cannot_cancel_after_the_event_starts(client, user_headers, make_event):
    from app.api.deps import get_clock

    booking = booking_for(client, user_headers, make_event(starts_at=future(1)))
    later = datetime.now(UTC) + timedelta(days=2)
    client.app.dependency_overrides[get_clock] = lambda: lambda: later

    assert cancel(client, user_headers, booking["id"]).status_code == 409


def test_simultaneous_cancels_return_seats_once(
    client, user_headers, make_event, db_session, pause_after_read, run_twice
):
    from app.core.clock import utc_now
    from app.models.booking import Booking
    from app.repositories.booking_repository import BookingRepository
    from app.repositories.event_repository import EventRepository
    from app.services.booking_service import BookingService

    booking_id = booking_for(client, user_headers, make_event())["id"]
    user_id = db_session.get(Booking, booking_id).user_id
    db_session.close()
    pause_after_read(BookingRepository)

    results = run_twice(
        lambda s: BookingService(
            EventRepository(s), BookingRepository(s), utc_now
        ).cancel(user_id, booking_id)
    )

    assert results == ["AlreadyCancelled", "ok"]
    assert seats_left(client, user_headers) == 10


def test_bookings_say_whether_they_can_be_cancelled(
    client, user_headers, make_event
):
    event = make_event()
    first = booking_for(client, user_headers, event, 1)
    booking_for(client, user_headers, event, 2)
    cancel(client, user_headers, first["id"])

    listed = client.get("/api/bookings/me", headers=user_headers).json()

    assert [b["can_cancel"] for b in listed] == [True, False]
