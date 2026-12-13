from datetime import datetime

from app.core.clock import Clock
from app.domain.errors import (
    DuplicateEventCode,
    EventAlreadyStarted,
    EventInPast,
    EventNotFound,
)
from app.models.event import Event
from app.schemas.event import EventFilters
from app.services.ports import EventStore


class EventService:
    def __init__(self, events: EventStore, clock: Clock):
        self._events = events
        self._clock = clock

    def create(self, details: dict) -> Event:
        self._require_future(details["starts_at"])
        code = details["code"].upper()
        if self._events.find_by_code(code):
            raise DuplicateEventCode
        return self._events.add(Event(**{**details, "code": code}))

    def _require_future(self, starts_at: datetime) -> None:
        if starts_at <= self._clock():
            raise EventInPast

    def list_upcoming(self) -> list[Event]:
        return self._events.list_upcoming(self._clock())

    def update(self, event_id: int, details: dict) -> Event:
        event = self._find_editable(event_id)
        self._require_future(details["starts_at"])
        for field, value in {**details, "code": details["code"].upper()}.items():
            setattr(event, field, value)
        self._events.save()
        return event

    def _find(self, event_id: int) -> Event:
        # Locked: every caller goes on to change or delete the event.
        event = self._events.get_for_update(event_id)
        if not event:
            raise EventNotFound
        return event

    def _find_editable(self, event_id: int) -> Event:
        event = self._find(event_id)
        if event.starts_at <= self._clock():
            raise EventAlreadyStarted
        return event

    def delete(self, event_id: int) -> None:
        self._events.delete(self._find(event_id))

    def add_seats(self, event_id: int, seats: int) -> Event:
        event = self._find_editable(event_id)
        event.seats_available += seats
        self._events.save()
        return event

    def search(self, filters: EventFilters) -> list[Event]:
        return self._events.search(self._clock(), filters)
