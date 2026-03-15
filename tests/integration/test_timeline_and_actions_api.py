from fastapi.testclient import TestClient

from app.main import app


def test_timeline_and_actions() -> None:
    client = TestClient(app)
    payload = {"title": "Timeline Task", "goal": "Goal", "type": "prd"}
    create_response = client.post("/tasks", json=payload)
    task_id = create_response.json()["task_id"]

    events_response = client.get(f"/tasks/{task_id}/events")
    assert events_response.status_code == 200
    assert isinstance(events_response.json(), list)

    rollback_points_response = client.get(f"/tasks/{task_id}/rollback-points")
    assert rollback_points_response.status_code == 200
    rollback_points = rollback_points_response.json()
    assert isinstance(rollback_points, list)
    assert rollback_points

    action_response = client.post(
        f"/tasks/{task_id}/actions",
        json={"action_type": "pause", "payload": {}},
    )
    assert action_response.status_code == 200
