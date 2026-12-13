import pytest

from tests.conftest import event_payload, future

EVENTS = "/api/events"


def test_admin_creates_an_event(client, admin_headers):
    response = client.post(EVENTS, json=event_payload(), headers=admin_headers)

    assert response.status_code == 201
    assert response.json()["id"]
    assert response.json()["code"] == "ROCK-01"


def test_only_admins_can_create_events(client, user_headers):
    as_user = client.post(EVENTS, json=event_payload(), headers=user_headers)
    anonymous = client.post(EVENTS, json=event_payload())

    assert as_user.status_code == 403
    assert anonymous.status_code == 401
