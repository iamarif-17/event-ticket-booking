def test_seed_creates_an_admin_who_can_log_in(client, db_session):
    from app.seed_admin import create_admin

    create_admin(db_session, "Boss@example.com", "s3cret-pass")
    create_admin(db_session, "boss@example.com", "s3cret-pass")  # safe to re-run

    token = client.post(
        "/api/auth/login",
        json={"email": "boss@example.com", "password": "s3cret-pass"},
    ).json()["access_token"]
    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.json()["role"] == "admin"
