from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.event import Event


class EventRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, event: Event) -> Event:
        self._session.add(event)
        self._session.commit()
        return event

    def find_by_code(self, code: str) -> Event | None:
        return self._session.scalar(select(Event).where(Event.code == code))
