"""Create or promote an admin: python -m app.seed_admin you@example.com"""

import sys
from getpass import getpass

from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.models.user import Role, User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import RegisterRequest
from app.services.auth_service import AuthService


def create_admin(session: Session, email: str, password: str) -> User:
    details = RegisterRequest(email=email, password=password)
    users = UserRepository(session)
    user = users.find_by_email(details.email.lower()) or AuthService(users).register(
        details.email, details.password
    )
    user.role = Role.ADMIN
    session.commit()
    return user


if __name__ == "__main__":
    Base.metadata.create_all(engine)
    with SessionLocal() as session:
        create_admin(session, sys.argv[1], getpass("Admin password: "))
    print("Admin ready")
