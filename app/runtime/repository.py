from typing import Protocol
from uuid import UUID

from app.runtime.state import RuntimeState


class RuntimeStateRepository(Protocol):
    def create(self, state: RuntimeState) -> RuntimeState:
        ...

    def update(self, state: RuntimeState) -> RuntimeState:
        ...

    def get(self, task_id: UUID) -> RuntimeState:
        ...


class InMemoryRuntimeStateRepository(RuntimeStateRepository):
    def __init__(self) -> None:
        self._states: dict[UUID, RuntimeState] = {}

    def create(self, state: RuntimeState) -> RuntimeState:
        self._states[state.task_id] = state
        return state

    def update(self, state: RuntimeState) -> RuntimeState:
        self._states[state.task_id] = state
        return state

    def get(self, task_id: UUID) -> RuntimeState:
        return self._states[task_id]
