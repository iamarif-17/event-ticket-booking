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
