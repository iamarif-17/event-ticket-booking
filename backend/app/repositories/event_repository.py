from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.domain.errors import DuplicateEventCode, EventHasBookings
from app.models.event import Event
from app.schemas.event import EventFilters


class EventRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, event: Event) -> Event:
        self._session.add(event)
        self.save()
        return event

    def save(self) -> None:
        try:
            self._session.commit()
        except IntegrityError as error:
            self._session.rollback()
            raise DuplicateEventCode from error

    def find_by_code(self, code: str) -> Event | None:
        return self._session.scalar(select(Event).where(Event.code == code))

    def list_upcoming(self, now: datetime) -> list[Event]:
        query = select(Event).where(Event.starts_at > now).order_by(Event.starts_at)
        return list(self._session.scalars(query))

    def delete(self, event: Event) -> None:
        self._session.delete(event)
        try:
            self._session.commit()
        except IntegrityError as error:  # a booking still points at it
            self._session.rollback()
            raise EventHasBookings from error

    def get_for_update(self, event_id: int) -> Event | None:
        """Lock the row until the transaction ends."""
        return self._session.get(
            Event, event_id, with_for_update=True, populate_existing=True
        )

    def search(self, now: datetime, filters: EventFilters) -> list[Event]:
        conditions = [Event.starts_at > now]
        if filters.name:
            conditions.append(Event.name.icontains(filters.name, autoescape=True))
        if filters.venue:
            conditions.append(Event.venue.icontains(filters.venue, autoescape=True))
        if filters.category:
            conditions.append(Event.category == filters.category)
        if filters.date_from:
            conditions.append(Event.starts_at >= filters.date_from)
        if filters.date_to:
            conditions.append(Event.starts_at <= filters.date_to)
        if filters.price_min is not None:
            conditions.append(Event.price >= filters.price_min)
        if filters.price_max is not None:
            conditions.append(Event.price <= filters.price_max)
        query = select(Event).where(*conditions).order_by(Event.starts_at)
        return list(self._session.scalars(query))
