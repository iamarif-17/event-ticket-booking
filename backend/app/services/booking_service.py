from app.core.clock import Clock
from app.domain.errors import (
    AlreadyCancelled,
    BookingNotFound,
    EventAlreadyStarted,
    EventNotFound,
    NotBookingOwner,
    NotEnoughSeats,
)
from app.models.booking import Booking, BookingStatus
from app.services.ports import BookingStore, EventStore


class BookingService:
    def __init__(self, events: EventStore, bookings: BookingStore, clock: Clock):
        self._events = events
        self._bookings = bookings
        self._clock = clock

    def book(self, user_id: int, event_id: int, tickets: int) -> Booking:
        event = self._events.get_for_update(event_id)
        if not event:
            raise EventNotFound
        if event.starts_at <= self._clock():
            raise EventAlreadyStarted
        if tickets > event.seats_available:
            raise NotEnoughSeats
        event.seats_available -= tickets
        booking = self._bookings.add(
            Booking(
                user_id=user_id,
                event=event,
                tickets=tickets,
                total_price=event.price * tickets,
                booked_at=self._clock(),
            )
        )
        return self._mark_cancellable(booking)

    def list_for_user(self, user_id: int) -> list[Booking]:
        bookings = self._bookings.list_for_user(user_id)
        return [self._mark_cancellable(booking) for booking in bookings]

    def cancel(self, user_id: int, booking_id: int) -> Booking:
        booking = self._bookings.get_for_update(booking_id)
        if not booking:
            raise BookingNotFound
        if booking.user_id != user_id:
            raise NotBookingOwner
        if booking.status == BookingStatus.CANCELLED:
            raise AlreadyCancelled
        event = self._events.get_for_update(booking.event_id)
        if event.starts_at <= self._clock():
            raise EventAlreadyStarted
        event.seats_available += booking.tickets
        booking.status = BookingStatus.CANCELLED
        self._bookings.save()
        return self._mark_cancellable(booking)

    def _mark_cancellable(self, booking: Booking) -> Booking:
        booking.can_cancel = (
            booking.status == BookingStatus.CONFIRMED
            and booking.event.starts_at > self._clock()
        )
        return booking
