from datetime import UTC, datetime

import pytest


def test_database_blocks_a_racing_duplicate_code(db_session):
    from app.domain.errors import DuplicateEventCode
    from app.models.event import Event
    from app.repositories.event_repository import EventRepository

    def event():
        return Event(
            code="ROCK-01", name="n", venue="v", category="other",
            starts_at=datetime.now(UTC), price=1, seats_available=1,
        )

    events = EventRepository(db_session)
    events.add(event())

    with pytest.raises(DuplicateEventCode):
        events.add(event())
