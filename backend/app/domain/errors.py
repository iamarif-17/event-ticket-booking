class DomainError(Exception):
    """A broken business rule. Knows nothing about HTTP."""

    message = "Request cannot be completed"

    def __str__(self) -> str:
        return self.message


class EmailAlreadyRegistered(DomainError):
    message = "Email is already registered"


class InvalidCredentials(DomainError):
    message = "Invalid email or password"


class NotAuthenticated(DomainError):
    message = "Missing or invalid token"
