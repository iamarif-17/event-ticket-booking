from datetime import UTC, datetime, timedelta

from tests.conftest import future

EVENTS = "/api/events"


def set_time(client, when):
    from app.api.deps import get_clock

    client.app.dependency_overrides[get_clock] = lambda: lambda: when


def test_lists_only_upcoming_events_soonest_first(client, user_headers, make_event):
    make_event(code="LATER", starts_at=future(20))
    make_event(code="GONE", starts_at=future(1))
    make_event(code="SOON", starts_at=future(10))
    set_time(client, datetime.now(UTC) + timedelta(days=2))

    response = client.get(EVENTS, headers=user_headers)

    assert [event["code"] for event in response.json()] == ["SOON", "LATER"]


def test_listing_events_requires_login(client):
    assert client.get(EVENTS).status_code == 401
