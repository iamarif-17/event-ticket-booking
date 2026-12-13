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
