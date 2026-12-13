from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domain.errors import AdminRequired
from app.models.user import Role, User
from app.repositories.event_repository import EventRepository
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.event_service import EventService


# auto_error=False so that a missing header goes through our own 401.
bearer_scheme = HTTPBearer(auto_error=False)


def get_auth_service(session: Session = Depends(get_db)) -> AuthService:
    return AuthService(UserRepository(session))


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    auth: AuthService = Depends(get_auth_service),
) -> User:
    return auth.authenticate(credentials.credentials if credentials else "")


def get_event_service(session: Session = Depends(get_db)) -> EventService:
    return EventService(EventRepository(session))


def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != Role.ADMIN:
        raise AdminRequired
    return user
