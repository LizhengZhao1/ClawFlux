from fastapi.testclient import TestClient

from app.main import app


def test_create_and_get_task() -> None:
    client = TestClient(app)
    payload = {"title": "PRD -> Checklist", "goal": "Refine checklist", "type": "prd"}
    create_response = client.post("/tasks", json=payload)
    assert create_response.status_code == 200
    data = create_response.json()
    assert data["title"] == payload["title"]
    task_id = data["task_id"]

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 200
    assert get_response.json()["task_id"] == task_id
