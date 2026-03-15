from fastapi.testclient import TestClient

from app.main import app


def test_hitl_approval_requests() -> None:
    client = TestClient(app)
    payload = {"title": "File Task", "goal": "Goal", "target_path": "."}
    create_response = client.post("/tasks/local/file-organization", json=payload)
    task_id = create_response.json()["task_id"]

    approval_response = client.get(f"/hitl/{task_id}/approval-requests")
    assert approval_response.status_code == 200
    assert isinstance(approval_response.json(), list)
