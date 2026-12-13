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
