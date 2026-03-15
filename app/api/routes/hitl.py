from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import hitl_service, task_service
from app.schemas.hitl import SubmitApprovalRequest, SubmitUserInputRequest

router = APIRouter()


@router.get("/{task_id}/open-questions", response_model=list[str])
def get_open_questions(task_id: UUID) -> list[str]:
    try:
        task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    return hitl_service.get_open_questions(task_id)


@router.get("/{task_id}/approval-requests", response_model=list[dict])
def get_approval_requests(task_id: UUID) -> list[dict]:
    try:
        task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    return hitl_service.get_approval_requests(task_id)


@router.post("/{task_id}/submit-input")
def submit_input(task_id: UUID, payload: SubmitUserInputRequest) -> dict:
    try:
        task = task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    hitl_service.submit_user_input(task, payload.inputs, payload.actor)
    return {"status": "ok"}


@router.post("/{task_id}/submit-approval")
def submit_approval(task_id: UUID, payload: SubmitApprovalRequest) -> dict:
    try:
        task = task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    hitl_service.submit_approval(task, payload.approvals, payload.actor)
    return {"status": "ok"}
