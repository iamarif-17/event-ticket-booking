from app.models.event import Event
from app.repositories.event_repository import EventRepository


class EventService:
    def __init__(self, events: EventRepository):
        self._events = events

    def create(self, details: dict) -> Event:
        return self._events.add(Event(**details))
