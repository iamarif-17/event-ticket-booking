"""Token checks, tested through a probe route until real protected routes exist."""

import os
from datetime import UTC, datetime, timedelta

import jwt
import pytest
from fastapi import Depends
from fastapi.testclient import TestClient

CREDENTIALS = {"email": "asha@example.com", "password": "s3cret-pass"}


@pytest.fixture
def probe():
    from app.api.deps import get_current_user
    from app.main import create_app

    app = create_app()

    @app.get("/probe")
    def who_am_i(user=Depends(get_current_user)):
        return {"email": user.email}

    return TestClient(app)


def make_token(sub="1", secret=None, expires_in=timedelta(hours=1)):
    claims = {"sub": sub, "exp": datetime.now(UTC) + expires_in}
    return jwt.encode(claims, secret or os.environ["JWT_SECRET"], "HS256")


def bearer(token):
    return {"Authorization": f"Bearer {token}"}


def test_valid_token_identifies_the_user(probe):
    probe.post("/api/auth/register", json=CREDENTIALS)
    token = probe.post("/api/auth/login", json=CREDENTIALS).json()["access_token"]

    response = probe.get("/probe", headers=bearer(token))

    assert response.json() == {"email": CREDENTIALS["email"]}


@pytest.mark.parametrize(
    "headers",
    [
        {},
        bearer("not-a-jwt"),
        bearer(make_token(expires_in=timedelta(seconds=-1))),
        bearer(make_token(secret="someone-elses-secret-of-32-bytes!!")),
        bearer(make_token(sub="999")),  # user no longer exists
        bearer(make_token(sub="abc")),
    ],
    ids=["missing", "malformed", "expired", "forged", "unknown-user", "bad-sub"],
)
def test_bad_token_is_rejected(probe, headers):
    probe.post("/api/auth/register", json=CREDENTIALS)

    response = probe.get("/probe", headers=headers)

    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_me_returns_the_logged_in_user(client, user_headers):
    response = client.get("/api/auth/me", headers=user_headers)

    assert response.json() == {"email": "asha@example.com", "role": "user"}
