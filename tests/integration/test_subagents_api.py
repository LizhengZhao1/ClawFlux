from fastapi.testclient import TestClient

from app.main import app


def test_list_subagents() -> None:
    client = TestClient(app)
    payload = {"title": "Subagent Task", "goal": "Goal", "type": "file_organization"}
    create_response = client.post("/tasks", json=payload)
    task_id = create_response.json()["task_id"]

    response = client.get(f"/subagents?task_id={task_id}")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
