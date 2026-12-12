REGISTER = "/api/auth/register"
CREDENTIALS = {"email": "asha@example.com", "password": "s3cret-pass"}


def test_register_returns_201_without_the_password(client):
    response = client.post(REGISTER, json=CREDENTIALS)

    assert response.status_code == 201
    assert response.json()["email"] == CREDENTIALS["email"]
    assert "password" not in response.text
