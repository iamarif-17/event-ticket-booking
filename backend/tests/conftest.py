import os

import pytest
from fastapi.testclient import TestClient

# Always point the app at the test database: the fixtures drop tables.
os.environ["DATABASE_URL"] = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://tickets:tickets@localhost:5432/tickets_test",
)
os.environ["JWT_SECRET"] = "test-only-secret-at-least-32-bytes-long"


@pytest.fixture
def client():
    from app.main import create_app

    return TestClient(create_app())


@pytest.fixture(autouse=True)
def clean_database():
    """Give every test empty tables built from the current models."""
    import app.main  # noqa: F401  (importing the app registers every model)
    from app.db.base import Base
    from app.db.session import engine

    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)


@pytest.fixture
def db_session():
    from app.db.session import SessionLocal

    with SessionLocal() as session:
        yield session
