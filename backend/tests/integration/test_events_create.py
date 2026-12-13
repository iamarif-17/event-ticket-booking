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


@pytest.mark.parametrize(
    "override",
    [
        {"code": "  "},
        {"name": ""},
        {"venue": " "},
        {"category": "picnic"},
        {"price": "-1"},
        {"price": "9.999"},
        {"seats_available": -1},
        {"seats_available": "5"},
        {"starts_at": "2031-01-01T10:00:00"},  # no offset
    ],
)
def test_invalid_event_is_rejected(client, admin_headers, override):
    response = client.post(
        EVENTS, json=event_payload(**override), headers=admin_headers
    )

    assert response.status_code == 422


def test_event_in_the_past_is_rejected(client, admin_headers):
    response = client.post(
        EVENTS, json=event_payload(starts_at=future(-1)), headers=admin_headers
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Event must start in the future"


@pytest.mark.parametrize("code", ["ROCK-01", "  rock-01 "])
def test_event_code_must_be_unique(client, admin_headers, make_event, code):
    make_event()

    response = client.post(
        EVENTS, json=event_payload(code=code), headers=admin_headers
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Event code already exists"
