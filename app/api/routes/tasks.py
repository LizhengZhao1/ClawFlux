from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.api.dependencies import action_service, rollback_service, task_query_service, task_service
from app.domain.enums import ActionType, TaskStatus, TaskType
from app.schemas.action import ActionCreateRequest, ActionResponse
from app.schemas.checkpoint import RollbackPointResponse
from app.schemas.event import EventResponse
from app.schemas.local_task import (
    DocumentSummaryRequest,
    FileOrganizationRequest,
    RepoDiagnosisRequest,
)
from app.schemas.subagent import SubAgentSummaryResponse
from app.schemas.task import TaskCreateRequest, TaskResponse
from app.schemas.task_detail import ArtifactSummaryResponse, TaskDetailResponse, TaskSummaryResponse

router = APIRouter()


@router.post("", response_model=TaskResponse)
def create_task(payload: TaskCreateRequest) -> TaskResponse:
    task = task_service.create_task(payload.title, payload.goal, payload.type)
    return TaskResponse.model_validate(task)


@router.post("/local/file-organization", response_model=TaskResponse)
def create_file_task(payload: FileOrganizationRequest) -> TaskResponse:
    task = task_service.create_local_task(
        payload.title,
        payload.goal,
        TaskType.file_organization.value,
        [payload.target_path],
    )
    return TaskResponse.model_validate(task)


@router.post("/local/document-summary", response_model=TaskResponse)
def create_document_task(payload: DocumentSummaryRequest) -> TaskResponse:
    task = task_service.create_local_task(
        payload.title,
        payload.goal,
        TaskType.document_summary.value,
        [payload.target_path],
    )
    return TaskResponse.model_validate(task)


@router.post("/local/repo-diagnosis", response_model=TaskResponse)
def create_repo_task(payload: RepoDiagnosisRequest) -> TaskResponse:
    task = task_service.create_local_task(
        payload.title,
        payload.goal,
        TaskType.repo_diagnosis.value,
        [payload.repo_path],
    )
    return TaskResponse.model_validate(task)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: UUID) -> TaskResponse:
    try:
        task = task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    return TaskResponse.model_validate(task)


@router.get("", response_model=list[TaskSummaryResponse])
def list_tasks(status: TaskStatus | None = None) -> list[TaskSummaryResponse]:
    summaries = task_query_service.list_tasks(status)
    return [
        TaskSummaryResponse(
            task_id=summary.task.task_id,
            title=summary.task.title,
            type=summary.task.type,
            status=summary.task.status,
            current_stage=summary.task.current_stage,
            current_node=summary.task.current_node,
            progress=summary.task.progress,
            risk_level=summary.task.risk_level,
            updated_at=summary.task.updated_at,
            needs_user_input=summary.needs_user_input,
            needs_approval=summary.needs_approval,
            has_rollback_points=summary.has_rollback_points,
            active_subagent_count=summary.active_subagent_count,
        )
        for summary in summaries
    ]


@router.get("/{task_id}/detail", response_model=TaskDetailResponse)
def get_task_detail(task_id: UUID) -> TaskDetailResponse:
    try:
        detail = task_query_service.get_detail(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    current_run = None
    if detail.current_run is not None:
        current_run = {
            "run_id": detail.current_run.run_id,
            "run_status": detail.current_run.run_status,
            "started_at": detail.current_run.started_at,
            "ended_at": detail.current_run.ended_at,
        }
    return TaskDetailResponse(
        task_id=detail.task.task_id,
        title=detail.task.title,
        goal=detail.task.goal,
        type=detail.task.type,
        status=detail.task.status,
        current_stage=detail.task.current_stage,
        current_node=detail.task.current_node,
        progress=detail.task.progress,
        risk_level=detail.task.risk_level,
        created_at=detail.task.created_at,
        updated_at=detail.task.updated_at,
        current_run=current_run,
        timeline=[EventResponse.model_validate(event) for event in detail.timeline],
        rollback_points=[
            RollbackPointResponse(
                checkpoint_id=point.checkpoint_id,
                node_name=point.node_name,
                created_at=point.created_at,
                summary=point.summary,
                rollbackable=point.rollbackable,
            )
            for point in detail.rollback_points
        ],
        artifacts=[
            ArtifactSummaryResponse(
                artifact_id=artifact.artifact_id,
                artifact_type=artifact.artifact_type,
                version=artifact.version,
                summary=artifact.summary,
                status=artifact.status,
            )
            for artifact in detail.artifacts
        ],
        subagents=[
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
            for subagent in detail.subagents
        ],
        needs_user_input=detail.needs_user_input,
        needs_approval=detail.needs_approval,
    )


@router.get("/{task_id}/events", response_model=list[EventResponse])
def list_events(task_id: UUID) -> list[EventResponse]:
    try:
        detail = task_query_service.get_detail(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    return [EventResponse.model_validate(event) for event in detail.timeline]


@router.get("/{task_id}/rollback-points", response_model=list[RollbackPointResponse])
def list_rollback_points(task_id: UUID, run_id: UUID | None = None) -> list[RollbackPointResponse]:
    try:
        task = task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    points = rollback_service.list_points(task.task_id)
    if run_id is not None:
        points = [point for point in points if point.run_id == run_id]
    return [
        RollbackPointResponse(
            checkpoint_id=point.checkpoint_id,
            node_name=point.node_name,
            created_at=point.created_at,
            summary=point.summary,
            rollbackable=point.rollbackable,
        )
        for point in points
    ]


@router.post("/{task_id}/actions", response_model=ActionResponse)
def create_action(task_id: UUID, payload: ActionCreateRequest) -> ActionResponse:
    try:
        task = task_service.get_task(task_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail="Task not found") from exc
    if payload.action_type == ActionType.rollback:
        checkpoint_id = payload.payload.get("checkpoint_id")
        if checkpoint_id is None:
            raise HTTPException(status_code=400, detail="checkpoint_id is required")
        try:
            checkpoint_uuid = UUID(checkpoint_id)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="checkpoint_id is invalid") from exc
        action = rollback_service.rollback(
            task,
            checkpoint_uuid,
            payload.payload.get("reason", ""),
            payload.actor,
        )
    else:
        action = action_service.create_action(
            task,
            payload.action_type,
            payload.payload,
            payload.actor,
        )
    return ActionResponse.model_validate(action)
