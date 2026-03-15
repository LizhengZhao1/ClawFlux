from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import result_service, rollback_service
from app.schemas.action import ActionResponse
from app.schemas.artifact import ArtifactResponse
from app.schemas.checkpoint import RollbackRequest

router = APIRouter()


@router.get("", response_model=list[ArtifactResponse])
def list_results(task_id: UUID) -> list[ArtifactResponse]:
    artifacts = result_service.list_results(task_id)
    return [ArtifactResponse.model_validate(artifact) for artifact in artifacts]


@router.get("/{artifact_id}", response_model=ArtifactResponse)
def get_artifact(artifact_id: UUID) -> ArtifactResponse:
    try:
        artifact = result_service.get_artifact(artifact_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Artifact not found") from exc
    return ArtifactResponse.model_validate(artifact)


@router.get("/{artifact_id}/versions", response_model=list[ArtifactResponse])
def list_versions(artifact_id: UUID) -> list[ArtifactResponse]:
    try:
        artifacts = result_service.list_versions(artifact_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Artifact not found") from exc
    return [ArtifactResponse.model_validate(artifact) for artifact in artifacts]


@router.post("/{artifact_id}/rollback", response_model=ActionResponse)
def rollback_artifact(artifact_id: UUID, payload: RollbackRequest) -> ActionResponse:
    try:
        action = rollback_service.rollback_artifact(artifact_id, payload.reason, payload.actor)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Artifact not found") from exc
    return ActionResponse.model_validate(action)
