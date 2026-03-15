from datetime import datetime
from typing import Any
from uuid import UUID

from app.domain.enums import ActionType
from app.schemas.common import APIModel


class ActionCreateRequest(APIModel):
    action_type: ActionType
    payload: dict[str, Any]
    actor: str = "user"


class ActionResponse(APIModel):
    action_id: UUID
    task_id: UUID
    run_id: UUID | None
    actor: str
    action_type: ActionType
    payload: dict[str, Any]
    created_at: datetime
