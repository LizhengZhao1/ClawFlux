from fastapi.testclient import TestClient

from app.main import app


def test_task_list() -> None:
    client = TestClient(app)
    payload = {"title": "List Task", "goal": "Goal", "type": "prd"}
    client.post("/tasks", json=payload)

    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert data
    assert "task_id" in data[0]
