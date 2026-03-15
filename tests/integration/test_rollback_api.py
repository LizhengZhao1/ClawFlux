from fastapi.testclient import TestClient

from app.api.dependencies import checkpoint_repo
from app.main import app


def test_rollback_checkpoint() -> None:
    client = TestClient(app)
    payload = {"title": "Rollback Task", "goal": "Trigger checkpoint", "type": "prd"}
    create_response = client.post("/tasks", json=payload)
    assert create_response.status_code == 200

    checkpoints = checkpoint_repo.list_all()
    assert checkpoints
    checkpoint_id = checkpoints[-1].checkpoint_id

    rollback_response = client.post(
        f"/checkpoints/{checkpoint_id}/rollback",
        json={"reason": "test rollback"},
    )
    assert rollback_response.status_code == 200
    assert rollback_response.json()["checkpoint_id"] == str(checkpoint_id)
