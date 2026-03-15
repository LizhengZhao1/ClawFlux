from uuid import UUID

from app.domain.models import Artifact
from app.repositories.base import ArtifactRepository


class ResultService:
    def __init__(self, artifact_repo: ArtifactRepository) -> None:
        self._artifact_repo = artifact_repo

    def list_results(self, task_id: UUID) -> list[Artifact]:
        return self._artifact_repo.list_by_task(task_id)

    def get_artifact(self, artifact_id: UUID) -> Artifact:
        return self._artifact_repo.get(artifact_id)

    def list_versions(self, artifact_id: UUID) -> list[Artifact]:
        return self._artifact_repo.list_versions(artifact_id)
