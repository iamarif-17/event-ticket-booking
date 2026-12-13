from datetime import UTC, datetime, timedelta

import pytest

from tests.conftest import future

EVENTS = "/api/events"


def test_admin_deletes_an_event(client, admin_headers, user_headers, make_event):
    url = f"{EVENTS}/{make_event()['id']}"

    assert client.delete(url, headers=user_headers).status_code == 403
    assert client.delete(url, headers=admin_headers).status_code == 204
    assert client.delete(url, headers=admin_headers).status_code == 404
