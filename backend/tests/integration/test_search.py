from datetime import UTC, datetime, timedelta

import pytest

from tests.conftest import future

SEARCH = "/api/events/search"


@pytest.fixture
def catalogue(make_event):
    make_event(code="ROCK", name="Rock Night", venue="Palace Grounds",
               category="concert", price="499.00", starts_at=future(10))
    make_event(code="PYCON", name="PyCon", venue="NIMHANS Hall",
               category="conference", price="1500.00", starts_at=future(20))
    make_event(code="CUP", name="City Cup", venue="Kanteerava Stadium",
               category="sports", price="200.00", starts_at=future(30))


@pytest.fixture
def search(client, user_headers, catalogue):
    def run(**params):
        response = client.get(SEARCH, params=params, headers=user_headers)
        assert response.status_code == 200, response.text
        return [event["code"] for event in response.json()]

    return run


def test_search_by_partial_name_or_venue_ignoring_case(search):
    assert search(name="rock") == ["ROCK"]
    assert search(venue="hall") == ["PYCON"]
    assert search(name="nothing") == []
    assert search() == ["ROCK", "PYCON", "CUP"]


def test_search_requires_login(client):
    assert client.get(SEARCH).status_code == 401


def test_wildcard_characters_are_searched_literally(search):
    assert search(name="%") == []
    assert search(venue="_") == []


def test_search_by_category(search):
    assert search(category="sports") == ["CUP"]


def test_search_by_price_range_inclusive(search):
    assert search(price_min="200", price_max="499") == ["ROCK", "CUP"]


def test_search_by_date_range(search):
    start = (datetime.now(UTC) + timedelta(days=15)).isoformat()
    end = (datetime.now(UTC) + timedelta(days=25)).isoformat()

    assert search(date_from=start, date_to=end) == ["PYCON"]


def test_filters_combine_with_and(search):
    assert search(name="c", price_max="300") == ["CUP"]


@pytest.mark.parametrize(
    "params",
    [
        {"price_min": "500", "price_max": "100"},
        {"date_from": "2031-02-01T00:00:00Z", "date_to": "2031-01-01T00:00:00Z"},
    ],
)
def test_inverted_ranges_are_rejected(client, user_headers, params):
    response = client.get(SEARCH, params=params, headers=user_headers)

    assert response.status_code == 422
