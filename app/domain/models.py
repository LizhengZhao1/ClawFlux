from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional
from uuid import UUID

from app.domain.enums import (
    ActionType,
    ArtifactType,
    RiskLevel,
    RunStatus,
    Stage,
    SubAgentRole,
    SubAgentStatus,
    TaskStatus,
)


@dataclass
class Task:
    task_id: UUID
    title: str
    goal: str
    type: str
    status: TaskStatus
    current_stage: Stage
    current_node: str
    progress: float
    risk_level: RiskLevel
    created_at: datetime
    updated_at: datetime


@dataclass
class Run:
    run_id: UUID
    task_id: UUID
    thread_id: str
    graph_version: str
    run_status: RunStatus
    started_at: datetime
    ended_at: Optional[datetime]
    resume_from_checkpoint_id: Optional[UUID]


@dataclass
class Checkpoint:
    checkpoint_id: UUID
    run_id: UUID
    node_name: str
    state_snapshot_ref: str
    artifact_refs: list[str]
    summary: str
    created_at: datetime
    rollbackable: bool


@dataclass
class Artifact:
    artifact_id: UUID
    task_id: UUID
    run_id: UUID
    artifact_type: ArtifactType
    version: int
    parent_artifact_id: Optional[UUID]
    summary: str
    content_ref: str
    status: str


@dataclass
class Action:
    action_id: UUID
    task_id: UUID
    run_id: Optional[UUID]
    actor: str
    action_type: ActionType
    payload: dict[str, Any]
    created_at: datetime


@dataclass
class SubAgentRun:
    subagent_run_id: UUID
    parent_task_id: UUID
    parent_run_id: UUID
    agent_name: str
    agent_role: SubAgentRole
    status: SubAgentStatus
    current_step: str
    current_action: str
    assigned_input: Optional[str]
    output_artifact_ids: list[UUID]
    need_user_input: bool
    need_approval: bool
    error_message: Optional[str]
    started_at: datetime
    updated_at: datetime
