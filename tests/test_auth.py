def test_register_and_login(client):
    # register
    resp = client.post(
        "/auth/register",
        json={"username": "testuser", "password": "password123"},
    )
    assert resp.status_code == 201

    # duplicate register should fail
    resp = client.post(
        "/auth/register",
        json={"username": "testuser", "password": "password123"},
    )
    assert resp.status_code == 400

    # login
    resp = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "password123"},
    )
    assert resp.status_code == 200
    data = resp.get_json()
    assert "access_token" in data

    # invalid login
    resp = client.post(
        "/auth/login",
        json={"username": "testuser", "password": "wrong"},
    )
    assert resp.status_code == 401

