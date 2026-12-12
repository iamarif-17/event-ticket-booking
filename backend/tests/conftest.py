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
