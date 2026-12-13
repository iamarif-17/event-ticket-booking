from datetime import datetime

from app.core.clock import Clock
from app.domain.errors import EventInPast
from app.models.event import Event
from app.repositories.event_repository import EventRepository


class EventService:
    def __init__(self, events: EventRepository, clock: Clock):
        self._events = events
        self._clock = clock

    def create(self, details: dict) -> Event:
        self._require_future(details["starts_at"])
        return self._events.add(Event(**details))

    def _require_future(self, starts_at: datetime) -> None:
        if starts_at <= self._clock():
            raise EventInPast
