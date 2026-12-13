from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.booking import Booking


class BookingRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, booking: Booking) -> Booking:
        """Commits the booking together with the seat change on the event."""
        self._session.add(booking)
        self._session.commit()
        return booking

    def list_for_user(self, user_id: int) -> list[Booking]:
        query = (
            select(Booking)
            .where(Booking.user_id == user_id)
            .options(joinedload(Booking.event))
            .order_by(Booking.booked_at.desc())
        )
        return list(self._session.scalars(query))

    def get_for_update(self, booking_id: int) -> Booking | None:
        return self._session.get(
            Booking, booking_id, with_for_update=True, populate_existing=True
        )

    def save(self) -> None:
        self._session.commit()
