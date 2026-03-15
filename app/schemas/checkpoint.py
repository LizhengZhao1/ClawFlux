from datetime import datetime
from uuid import UUID

from app.schemas.common import APIModel


class CheckpointResponse(APIModel):
    checkpoint_id: UUID
    run_id: UUID
    node_name: str
    state_snapshot_ref: str
    artifact_refs: list[str]
    summary: str
    created_at: datetime
    rollbackable: bool


class RollbackPointResponse(APIModel):
    checkpoint_id: UUID
    node_name: str
    created_at: datetime
    summary: str
    rollbackable: bool


class RollbackRequest(APIModel):
    reason: str
    actor: str = "user"
