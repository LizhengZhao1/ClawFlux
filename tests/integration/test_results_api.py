from fastapi.testclient import TestClient

from app.main import app


def test_results_detail_and_versions() -> None:
    client = TestClient(app)
    payload = {"title": "Doc Task", "goal": "Goal", "target_path": "."}
    create_response = client.post("/tasks/local/document-summary", json=payload)
    task_id = create_response.json()["task_id"]

    list_response = client.get(f"/results?task_id={task_id}")
    assert list_response.status_code == 200
    artifacts = list_response.json()
    assert artifacts
    artifact_id = artifacts[0]["artifact_id"]

    detail_response = client.get(f"/results/{artifact_id}")
    assert detail_response.status_code == 200

    versions_response = client.get(f"/results/{artifact_id}/versions")
    assert versions_response.status_code == 200

    rollback_response = client.post(
        f"/results/{artifact_id}/rollback",
        json={"reason": "test rollback", "actor": "tester"},
    )
    assert rollback_response.status_code == 200
