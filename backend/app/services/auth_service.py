from app.core.security import create_access_token, hash_password
from app.domain.errors import EmailAlreadyRegistered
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
        return create_access_token(user.id)
