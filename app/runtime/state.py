from dataclasses import dataclass
from typing import Any
from uuid import UUID

from app.domain.enums import Stage, TaskStatus, TaskType


@dataclass
class RuntimeState:
    task_id: UUID
    run_id: UUID
    thread_id: str
    user_goal: str
    task_type: TaskType
    task_plan: list[str]
    active_subagent_ids: list[UUID]
    pending_subagent_ids: list[UUID]
    completed_subagent_ids: list[UUID]
    failed_subagent_ids: list[UUID]
    status: TaskStatus
    current_stage: Stage
    current_node: str
    progress: float
    next_action: str
    need_user_input: bool
    need_approval: bool
    open_questions: list[str]
    approval_requests: list[dict[str, Any]]
    user_inputs: list[dict[str, Any]]
    target_paths: list[str]
    selected_tools: list[str]
    command_requests: list[dict[str, Any]]
    file_operation_plan: list[dict[str, Any]]
    artifact_ids: list[UUID]
    current_artifact_id: UUID | None
    current_artifact_summary: str | None
    latest_checkpoint_id: UUID | None
    resumable: bool
    resume_from_checkpoint_id: UUID | None
