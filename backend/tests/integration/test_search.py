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
