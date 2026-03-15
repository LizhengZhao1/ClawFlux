from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import rollback_service
from app.schemas.checkpoint import CheckpointResponse, RollbackRequest

router = APIRouter()


@router.post("/{checkpoint_id}/rollback", response_model=CheckpointResponse)
def rollback_checkpoint(checkpoint_id: UUID, payload: RollbackRequest) -> CheckpointResponse:
    try:
        checkpoint = rollback_service.rollback_by_checkpoint(
            checkpoint_id,
            payload.reason,
            payload.actor,
        )
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Checkpoint not found") from exc
    return CheckpointResponse.model_validate(checkpoint)
