from typing import Protocol
from uuid import UUID

from app.domain.models import Action, Artifact, Checkpoint, Run, SubAgentRun, Task


class TaskRepository(Protocol):
    def create(self, task: Task) -> Task:
        ...

    def get(self, task_id: UUID) -> Task:
        ...

    def update(self, task: Task) -> Task:
        ...

    def list(self) -> list[Task]:
        ...


class RunRepository(Protocol):
    def create(self, run: Run) -> Run:
        ...

    def get(self, run_id: UUID) -> Run:
        ...

    def update(self, run: Run) -> Run:
        ...

    def list_by_task(self, task_id: UUID) -> list[Run]:
        ...


class CheckpointRepository(Protocol):
    def create(self, checkpoint: Checkpoint) -> Checkpoint:
        ...

    def get(self, checkpoint_id: UUID) -> Checkpoint:
        ...

    def list_all(self) -> list[Checkpoint]:
        ...

    def list_by_run(self, run_id: UUID) -> list[Checkpoint]:
        ...


class ArtifactRepository(Protocol):
    def create(self, artifact: Artifact) -> Artifact:
        ...

    def get(self, artifact_id: UUID) -> Artifact:
        ...

    def list_by_task(self, task_id: UUID) -> list[Artifact]:
        ...

    def list_versions(self, artifact_id: UUID) -> list[Artifact]:
        ...


class ActionRepository(Protocol):
    def create(self, action: Action) -> Action:
        ...

    def list_by_task(self, task_id: UUID) -> list[Action]:
        ...


class SubAgentRunRepository(Protocol):
    def create(self, subagent_run: SubAgentRun) -> SubAgentRun:
        ...

    def update(self, subagent_run: SubAgentRun) -> SubAgentRun:
        ...

    def get(self, subagent_run_id: UUID) -> SubAgentRun:
        ...

    def list_by_task(self, task_id: UUID) -> list[SubAgentRun]:
        ...

    def list_by_run(self, run_id: UUID) -> list[SubAgentRun]:
        ...
