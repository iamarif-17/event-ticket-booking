from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.domain.errors import (
    AdminRequired,
    AlreadyCancelled,
    BookingNotFound,
    DomainError,
    DuplicateEventCode,
    EventAlreadyStarted,
    EventHasBookings,
    EventInPast,
    EventNotFound,
    EmailAlreadyRegistered,
    InvalidCredentials,
    NotBookingOwner,
    NotEnoughSeats,
    NotAuthenticated,
)

# The single place where business errors become HTTP status codes.
STATUS_CODES: dict[type[DomainError], int] = {
    AdminRequired: 403,
    EventInPast: 422,
    BookingNotFound: 404,
    NotBookingOwner: 403,
    AlreadyCancelled: 409,
    EventHasBookings: 409,
    NotEnoughSeats: 409,
    EventAlreadyStarted: 409,
    EventNotFound: 404,
    DuplicateEventCode: 409,
    EmailAlreadyRegistered: 409,
    InvalidCredentials: 401,
    NotAuthenticated: 401,
}


def handle_domain_error(_: Request, error: DomainError) -> JSONResponse:
    status = STATUS_CODES[type(error)]
    headers = {"WWW-Authenticate": "Bearer"} if status == 401 else None
    return JSONResponse({"detail": str(error)}, status, headers)


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DomainError, handle_domain_error)
