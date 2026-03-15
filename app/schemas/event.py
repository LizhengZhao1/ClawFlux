from datetime import datetime
from typing import Optional
from uuid import UUID

from app.events.models import EventType
from app.schemas.common import APIModel


class EventResponse(APIModel):
    event_id: UUID
    task_id: UUID
    run_id: Optional[UUID]
    event_type: EventType
    payload: dict
    created_at: datetime
