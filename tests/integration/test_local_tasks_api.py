from fastapi.testclient import TestClient

from app.main import app


def test_create_file_task() -> None:
    client = TestClient(app)
    payload = {"title": "File Task", "goal": "Goal", "target_path": "."}
    response = client.post("/tasks/local/file-organization", json=payload)
    assert response.status_code == 200


def test_create_document_task() -> None:
    client = TestClient(app)
    payload = {"title": "Doc Task", "goal": "Goal", "target_path": "."}
    response = client.post("/tasks/local/document-summary", json=payload)
    assert response.status_code == 200


def test_create_repo_task() -> None:
    client = TestClient(app)
    payload = {"title": "Repo Task", "goal": "Goal", "repo_path": "."}
    response = client.post("/tasks/local/repo-diagnosis", json=payload)
    assert response.status_code == 200
