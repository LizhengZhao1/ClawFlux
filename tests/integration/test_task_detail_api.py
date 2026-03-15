from fastapi.testclient import TestClient

from app.main import app


def test_task_detail() -> None:
    client = TestClient(app)
    payload = {"title": "Detail Task", "goal": "Goal", "type": "prd"}
    create_response = client.post("/tasks", json=payload)
    assert create_response.status_code == 200
    task_id = create_response.json()["task_id"]

    detail_response = client.get(f"/tasks/{task_id}/detail")
    assert detail_response.status_code == 200
    data = detail_response.json()
    assert data["task_id"] == task_id
    assert "timeline" in data
    assert "rollback_points" in data
    assert "subagents" in data
