from datetime import datetime
from typing import Optional
from uuid import UUID

from app.domain.enums import ArtifactType, RiskLevel, RunStatus, Stage, TaskStatus
from app.schemas.checkpoint import RollbackPointResponse
from app.schemas.common import APIModel
from app.schemas.event import EventResponse
from app.schemas.subagent import SubAgentSummaryResponse


class RunSummaryResponse(APIModel):
    run_id: UUID
    run_status: RunStatus
    started_at: datetime
    ended_at: Optional[datetime]


class ArtifactSummaryResponse(APIModel):
    artifact_id: UUID
    artifact_type: ArtifactType
    version: int
    summary: str
    status: str


class TaskSummaryResponse(APIModel):
    task_id: UUID
    title: str
    type: str
    status: TaskStatus
    current_stage: Stage
    current_node: str
    progress: float
    risk_level: RiskLevel
    updated_at: datetime
    needs_user_input: bool
    needs_approval: bool
    has_rollback_points: bool
    active_subagent_count: int


class TaskDetailResponse(APIModel):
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
    current_run: Optional[RunSummaryResponse]
    timeline: list[EventResponse]
    rollback_points: list[RollbackPointResponse]
    artifacts: list[ArtifactSummaryResponse]
    subagents: list[SubAgentSummaryResponse]
    needs_user_input: bool
    needs_approval: bool
