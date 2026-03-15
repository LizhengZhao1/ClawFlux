from uuid import UUID

from app.domain.enums import ArtifactType
from app.schemas.common import APIModel


class ArtifactResponse(APIModel):
    artifact_id: UUID
    task_id: UUID
    run_id: UUID
    artifact_type: ArtifactType
    version: int
    parent_artifact_id: UUID | None
    summary: str
    content_ref: str
    status: str
