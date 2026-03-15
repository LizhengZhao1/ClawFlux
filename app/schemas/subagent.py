from datetime import datetime
from uuid import UUID

from app.domain.enums import SubAgentRole, SubAgentStatus
from app.schemas.common import APIModel


class SubAgentRunResponse(APIModel):
    subagent_run_id: UUID
    parent_task_id: UUID
    parent_run_id: UUID
    agent_name: str
    agent_role: SubAgentRole
    status: SubAgentStatus
    current_step: str
    current_action: str
    assigned_input: str | None
    output_artifact_ids: list[UUID]
    need_user_input: bool
    need_approval: bool
    error_message: str | None
    started_at: datetime
    updated_at: datetime


class SubAgentSummaryResponse(APIModel):
    subagent_run_id: UUID
    agent_name: str
    agent_role: SubAgentRole
    status: SubAgentStatus
    current_action: str
    assigned_input: str | None
    output_artifact_count: int
    need_user_input: bool
    need_approval: bool
    error_message: str | None
    updated_at: datetime
