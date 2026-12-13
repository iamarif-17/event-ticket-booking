import os
from datetime import UTC, datetime, timedelta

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


def future(days=30):
    return (datetime.now(UTC) + timedelta(days=days)).isoformat()


def event_payload(**overrides):
    return {
        "code": "ROCK-01",
        "name": "Rock Night",
        "venue": "Palace Grounds",
        "category": "concert",
        "starts_at": future(),
        "price": "499.00",
        "seats_available": 10,
        **overrides,
    }


@pytest.fixture
def login_as(client):
    def login(email, password="s3cret-pass"):
        credentials = {"email": email, "password": password}
        client.post("/api/auth/register", json=credentials)
        token = client.post("/api/auth/login", json=credentials).json()["access_token"]
        return {"Authorization": f"Bearer {token}"}

    return login


@pytest.fixture
def user_headers(login_as):
    return login_as("asha@example.com")


@pytest.fixture
def admin_headers(login_as, db_session):
    from app.models.user import Role, User

    headers = login_as("admin@example.com")
    db_session.query(User).filter_by(email="admin@example.com").update(
        {"role": Role.ADMIN}
    )
    db_session.commit()
    return headers


@pytest.fixture
def make_event(client, admin_headers):
    def make(**overrides):
        response = client.post(
            "/api/events", json=event_payload(**overrides), headers=admin_headers
        )
        assert response.status_code == 201, response.text
        return response.json()

    return make
