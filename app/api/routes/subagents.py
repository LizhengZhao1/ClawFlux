from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import subagent_service, task_service
from app.schemas.subagent import SubAgentRunResponse, SubAgentSummaryResponse

router = APIRouter()


@router.get("", response_model=list[SubAgentSummaryResponse])
def list_subagents(task_id: UUID, run_id: UUID | None = None) -> list[SubAgentSummaryResponse]:
    try:
        task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    subagents = (
        subagent_service.list_by_run(run_id)
        if run_id is not None
        else subagent_service.list_by_task(task_id)
    )
    return [
        SubAgentSummaryResponse(
            subagent_run_id=subagent.subagent_run_id,
            agent_name=subagent.agent_name,
            agent_role=subagent.agent_role,
            status=subagent.status,
            current_action=subagent.current_action,
            assigned_input=subagent.assigned_input,
            output_artifact_count=len(subagent.output_artifact_ids),
            need_user_input=subagent.need_user_input,
            need_approval=subagent.need_approval,
            error_message=subagent.error_message,
            updated_at=subagent.updated_at,
        )
        for subagent in subagents
    ]


@router.get("/{subagent_run_id}", response_model=SubAgentRunResponse)
def get_subagent(subagent_run_id: UUID) -> SubAgentRunResponse:
    try:
        subagent = subagent_service.get(subagent_run_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Subagent not found") from exc
    return SubAgentRunResponse.model_validate(subagent)
