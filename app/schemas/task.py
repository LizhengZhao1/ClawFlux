from datetime import datetime
from uuid import UUID

from pydantic import Field

from app.domain.enums import RiskLevel, Stage, TaskStatus
from app.schemas.common import APIModel


class TaskCreateRequest(APIModel):
    title: str
    goal: str
    type: str = Field(default="generic")


class TaskResponse(APIModel):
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
