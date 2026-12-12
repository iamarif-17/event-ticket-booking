from app.core.security import (
    create_access_token,
    hash_password,
    read_user_id,
    verify_password,
)
from app.domain.errors import (
    EmailAlreadyRegistered,
    InvalidCredentials,
    NotAuthenticated,
)
from app.models.user import User
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, users: UserRepository):
        self._users = users

    def register(self, email: str, password: str) -> User:
        email = email.lower()
        if self._users.find_by_email(email):
            raise EmailAlreadyRegistered
        user = User(email=email, password_hash=hash_password(password))
        return self._users.add(user)

    def login(self, email: str, password: str) -> str:
        user = self._users.find_by_email(email.lower())
        if not user or not verify_password(password, user.password_hash):
            raise InvalidCredentials
        return create_access_token(user.id)

    def authenticate(self, token: str) -> User:
        user_id = read_user_id(token)
        user = self._users.find_by_id(user_id) if user_id else None
        if not user:
            raise NotAuthenticated
        return user
