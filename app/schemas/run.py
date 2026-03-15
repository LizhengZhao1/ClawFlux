from datetime import datetime
from typing import Optional
from uuid import UUID

from app.domain.enums import RunStatus
from app.schemas.common import APIModel


class RunResponse(APIModel):
    run_id: UUID
    task_id: UUID
    thread_id: str
    graph_version: str
    run_status: RunStatus
    started_at: datetime
    ended_at: Optional[datetime]
    resume_from_checkpoint_id: Optional[UUID]
