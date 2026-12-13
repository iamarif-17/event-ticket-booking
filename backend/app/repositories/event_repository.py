from sqlalchemy.orm import Session

from app.models.event import Event


class EventRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, event: Event) -> Event:
        self._session.add(event)
        self._session.commit()
        return event
