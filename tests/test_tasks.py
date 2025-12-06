def get_token(client, username="user1", password="pass123"):
    client.post("/auth/register", json={"username": username, "password": password})
    resp = client.post("/auth/login", json={"username": username, "password": password})
    return resp.get_json()["access_token"]


def test_task_crud_flow(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    # create
    resp = client.post(
        "/tasks",
        json={"title": "Task 1", "description": "desc"},
        headers=headers,
    )
    assert resp.status_code == 201
    task = resp.get_json()
    task_id = task["id"]

    # list
    resp = client.get("/tasks", headers=headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["total"] == 1

    # get single
    resp = client.get(f"/tasks/{task_id}", headers=headers)
    assert resp.status_code == 200
    assert resp.get_json()["title"] == "Task 1"

    # update
    resp = client.put(
        f"/tasks/{task_id}",
        json={"completed": True},
        headers=headers,
    )
    assert resp.status_code == 200
    assert resp.get_json()["completed"] is True

    # delete
    resp = client.delete(f"/tasks/{task_id}", headers=headers)
    assert resp.status_code == 204

    # ensure deleted
    resp = client.get("/tasks", headers=headers)
    assert resp.status_code == 200
    assert resp.get_json()["total"] == 0


def test_auth_required_for_tasks(client):
    # no token
    resp = client.get("/tasks")
    assert resp.status_code == 401

    resp = client.post("/tasks", json={"title": "No auth"})
    assert resp.status_code == 401

