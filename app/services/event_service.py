from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.events.bus import InMemoryEventBus
from app.events.models import Event, EventType


class EventService:
    def __init__(self, event_bus: InMemoryEventBus) -> None:
        self._event_bus = event_bus

    def record_event(
        self,
        task_id: UUID,
        event_type: EventType,
        payload: dict,
        run_id: UUID | None = None,
    ) -> Event:
        event = Event(
            event_id=uuid4(),
            task_id=task_id,
            run_id=run_id,
            event_type=event_type,
            payload=payload,
            created_at=datetime.now(timezone.utc),
        )
        self._event_bus.publish(event)
        return event
