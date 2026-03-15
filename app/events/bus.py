from uuid import UUID

from app.events.models import Event


class InMemoryEventBus:
    def __init__(self) -> None:
        self._events: list[Event] = []

    def publish(self, event: Event) -> None:
        self._events.append(event)

    def list_all(self) -> list[Event]:
        return list(self._events)

    def list_by_task(self, task_id: UUID) -> list[Event]:
        return [event for event in self._events if event.task_id == task_id]
