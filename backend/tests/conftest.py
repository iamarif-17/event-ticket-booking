import os
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from functools import partial

import bcrypt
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

    # Pooled connections cache the ids of enum types that are about to be dropped.
    engine.dispose()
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


@pytest.fixture
def pause_after_read(monkeypatch):
    """Force two threads to both read a row before either one writes.

    With a row lock the second read blocks in the database, the barrier times
    out and the calls run one after the other.
    """

    def patch(repository_class):
        barrier = threading.Barrier(2)
        for name in ("get", "get_for_update"):
            original = getattr(repository_class, name, None)
            if original is None:
                continue

            def paused(self, row_id, _original=original):
                row = _original(self, row_id)
                try:
                    barrier.wait(timeout=1)
                except threading.BrokenBarrierError:
                    pass
                return row

            monkeypatch.setattr(repository_class, name, paused)

    return patch


@pytest.fixture
def run_twice():
    """Run an action in two threads, each with its own database session."""
    from app.db.session import SessionLocal

    def run(action):
        def attempt(_):
            with SessionLocal() as session:
                try:
                    action(session)
                    return "ok"
                except Exception as error:
                    return type(error).__name__

        with ThreadPoolExecutor(2) as pool:
            return sorted(pool.map(attempt, range(2)))

    return run


@pytest.fixture(autouse=True)
def fast_password_hashing(monkeypatch):
    """bcrypt is slow by design; use its cheapest setting in tests only."""
    monkeypatch.setattr(bcrypt, "gensalt", partial(bcrypt.gensalt, rounds=4))
