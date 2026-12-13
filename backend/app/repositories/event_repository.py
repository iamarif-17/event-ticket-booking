from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.domain.errors import DuplicateEventCode
from app.models.event import Event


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
