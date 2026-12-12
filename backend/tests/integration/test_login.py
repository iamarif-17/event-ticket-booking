import os

import jwt
import pytest

LOGIN = "/api/auth/login"
CREDENTIALS = {"email": "asha@example.com", "password": "s3cret-pass"}


@pytest.fixture
def registered_user(client):
    client.post("/api/auth/register", json=CREDENTIALS)


def test_valid_login_returns_an_expiring_jwt(client, registered_user):
    response = client.post(LOGIN, json=CREDENTIALS)

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    claims = jwt.decode(
        response.json()["access_token"],
        os.environ["JWT_SECRET"],
        algorithms=["HS256"],
        options={"require": ["sub", "exp"]},
    )
    assert claims["sub"]
