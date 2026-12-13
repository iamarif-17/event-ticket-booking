class DomainError(Exception):
    """A broken business rule. Knows nothing about HTTP."""

    message = "Request cannot be completed"

    def __str__(self) -> str:
        return self.message


class EmailAlreadyRegistered(DomainError):
    message = "Email is already registered"


class InvalidCredentials(DomainError):
    message = "Invalid email or password"


class AdminRequired(DomainError):
    message = "Admin access required"


class EventInPast(DomainError):
    message = "Event must start in the future"


class DuplicateEventCode(DomainError):
    message = "Event code already exists"


class EventNotFound(DomainError):
    message = "Event not found"


class EventAlreadyStarted(DomainError):
    message = "Event has already started"


class NotEnoughSeats(DomainError):
    message = "Not enough seats available"


class EventHasBookings(DomainError):
    message = "Event has bookings and cannot be deleted"


class BookingNotFound(DomainError):
    message = "Booking not found"


class NotBookingOwner(DomainError):
    message = "You can only cancel your own bookings"


class AlreadyCancelled(DomainError):
    message = "Booking is already cancelled"


class NotAuthenticated(DomainError):
    message = "Missing or invalid token"
