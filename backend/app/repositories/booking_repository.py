from sqlalchemy.orm import Session

from app.models.booking import Booking


class BookingRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, booking: Booking) -> Booking:
        """Commits the booking together with the seat change on the event."""
        self._session.add(booking)
        self._session.commit()
        return booking
