import pytest


def test_database_blocks_a_duplicate_that_slips_past_the_service(db_session):
    """Two simultaneous sign-ups can both pass the service's lookup."""
    from app.domain.errors import EmailAlreadyRegistered
    from app.models.user import User
    from app.repositories.user_repository import UserRepository

    users = UserRepository(db_session)
    users.add(User(email="asha@example.com", password_hash="x"))

    with pytest.raises(EmailAlreadyRegistered):
        users.add(User(email="asha@example.com", password_hash="y"))
