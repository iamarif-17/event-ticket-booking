from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:
    def __init__(self, session: Session):
        self._session = session

    def add(self, user: User) -> User:
        self._session.add(user)
        self._session.commit()
        return user
