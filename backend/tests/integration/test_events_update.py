from datetime import UTC, datetime, timedelta

from tests.conftest import event_payload, future

EVENTS = "/api/events"


def changes(**overrides):
    payload = event_payload(**overrides)
    del payload["seats_available"]
    return payload


def test_admin_updates_an_event_keeping_its_code(client, admin_headers, make_event):
    event = make_event()

    response = client.put(
        f"{EVENTS}/{event['id']}",
        json=changes(name="Jazz Night"),
        headers=admin_headers,
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Jazz Night"
    assert response.json()["seats_available"] == 10


def test_only_admins_can_update(client, user_headers, make_event):
    event = make_event()

    response = client.put(
        f"{EVENTS}/{event['id']}", json=changes(), headers=user_headers
    )

    assert response.status_code == 403


def test_unknown_event_cannot_be_updated(client, admin_headers):
    response = client.put(f"{EVENTS}/999", json=changes(), headers=admin_headers)

    assert response.status_code == 404


def put(client, headers, event, **overrides):
    return client.put(
        f"{EVENTS}/{event['id']}", json=changes(**overrides), headers=headers
    )


def test_cannot_take_another_events_code(client, admin_headers, make_event):
    make_event(code="TAKEN")
    event = make_event()

    assert put(client, admin_headers, event, code="taken").status_code == 409


def test_cannot_move_an_event_into_the_past(client, admin_headers, make_event):
    response = put(client, admin_headers, make_event(), starts_at=future(-1))

    assert response.status_code == 422


def test_update_cannot_overwrite_seats(client, admin_headers, make_event):
    event = make_event()
    body = {**changes(), "seats_available": 999}

    response = client.put(
        f"{EVENTS}/{event['id']}", json=body, headers=admin_headers
    )

    assert response.status_code == 422


def test_started_event_cannot_be_edited(client, admin_headers, make_event):
    from app.api.deps import get_clock

    event = make_event(starts_at=future(1))
    later = datetime.now(UTC) + timedelta(days=2)
    client.app.dependency_overrides[get_clock] = lambda: lambda: later

    response = put(client, admin_headers, event, starts_at=future(5))

    assert response.status_code == 409
