from datetime import UTC, datetime, timedelta

import pytest

from tests.conftest import future

EVENTS = "/api/events"


def test_admin_deletes_an_event(client, admin_headers, user_headers, make_event):
    url = f"{EVENTS}/{make_event()['id']}"

    assert client.delete(url, headers=user_headers).status_code == 403
    assert client.delete(url, headers=admin_headers).status_code == 204
    assert client.delete(url, headers=admin_headers).status_code == 404


def add_seats(client, headers, event, seats):
    return client.post(
        f"{EVENTS}/{event['id']}/add-seats", json={"seats": seats}, headers=headers
    )


def test_admin_adds_seats(client, admin_headers, make_event):
    response = add_seats(client, admin_headers, make_event(), 50)

    assert response.status_code == 200
    assert response.json()["seats_available"] == 60


@pytest.mark.parametrize("seats", [0, -5, 1.5, "5", True])
def test_invalid_seat_count_is_rejected(client, admin_headers, make_event, seats):
    assert add_seats(client, admin_headers, make_event(), seats).status_code == 422


def test_only_admins_add_seats(client, user_headers, make_event):
    assert add_seats(client, user_headers, make_event(), 5).status_code == 403


def test_no_seats_for_a_started_event(client, admin_headers, make_event):
    from app.api.deps import get_clock

    event = make_event(starts_at=future(1))
    later = datetime.now(UTC) + timedelta(days=2)
    client.app.dependency_overrides[get_clock] = lambda: lambda: later

    assert add_seats(client, admin_headers, event, 5).status_code == 409


def test_simultaneous_add_seats_are_not_lost(
    client, user_headers, make_event, pause_after_read, run_twice
):
    from app.core.clock import utc_now
    from app.repositories.event_repository import EventRepository
    from app.services.event_service import EventService

    event = make_event()
    pause_after_read(EventRepository)

    run_twice(
        lambda s: EventService(EventRepository(s), utc_now).add_seats(event["id"], 5)
    )

    listed = client.get(EVENTS, headers=user_headers).json()
    assert listed[0]["seats_available"] == 20
