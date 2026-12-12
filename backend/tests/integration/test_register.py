import bcrypt
import pytest
from sqlalchemy import select

REGISTER = "/api/auth/register"
CREDENTIALS = {"email": "asha@example.com", "password": "s3cret-pass"}


def test_register_returns_201_without_the_password(client):
    response = client.post(REGISTER, json=CREDENTIALS)

    assert response.status_code == 201
    assert response.json()["email"] == CREDENTIALS["email"]
    assert "password" not in response.text


def test_password_is_stored_hashed(client, db_session):
    from app.models.user import User

    client.post(REGISTER, json=CREDENTIALS)

    user = db_session.scalars(select(User)).one()
    assert user.password_hash != CREDENTIALS["password"]
    assert bcrypt.checkpw(
        CREDENTIALS["password"].encode(), user.password_hash.encode()
    )


def test_duplicate_email_is_rejected_ignoring_case(client):
    client.post(REGISTER, json=CREDENTIALS)

    response = client.post(
        REGISTER, json={**CREDENTIALS, "email": "ASHA@Example.com"}
    )

    assert response.status_code == 409
    assert response.json()["detail"] == "Email is already registered"


@pytest.mark.parametrize(
    "override",
    [
        {"email": "not-an-email"},
        {"password": "short"},
        {"password": "x" * 73},  # bcrypt only accepts 72 bytes
        {"password": "\u00e9" * 37},  # 37 characters, 74 bytes
    ],
)
def test_invalid_registration_is_rejected(client, override):
    response = client.post(REGISTER, json={**CREDENTIALS, **override})

    assert response.status_code == 422


def test_public_registration_cannot_create_an_admin(client):
    response = client.post(REGISTER, json={**CREDENTIALS, "role": "admin"})

    assert response.json()["role"] == "user"
