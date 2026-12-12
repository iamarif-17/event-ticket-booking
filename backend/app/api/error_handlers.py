from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.domain.errors import (
    DomainError,
    EmailAlreadyRegistered,
    InvalidCredentials,
)

# The single place where business errors become HTTP status codes.
STATUS_CODES: dict[type[DomainError], int] = {
    EmailAlreadyRegistered: 409,
    InvalidCredentials: 401,
}


def handle_domain_error(_: Request, error: DomainError) -> JSONResponse:
    return JSONResponse({"detail": str(error)}, STATUS_CODES[type(error)])


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DomainError, handle_domain_error)
