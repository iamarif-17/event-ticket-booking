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


def test_wrong_password_and_unknown_email_look_identical(client, registered_user):
    wrong_password = client.post(LOGIN, json={**CREDENTIALS, "password": "nope-nope"})
    unknown_email = client.post(LOGIN, json={**CREDENTIALS, "email": "no@example.com"})

    assert wrong_password.status_code == unknown_email.status_code == 401
    assert wrong_password.json() == unknown_email.json()


def test_overlong_password_is_just_a_failed_login(client, registered_user):
    response = client.post(LOGIN, json={**CREDENTIALS, "password": "x" * 100})

    assert response.status_code == 401
