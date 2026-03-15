from uuid import UUID

from app.domain.models import Action, Artifact, Checkpoint, Run, SubAgentRun, Task
from app.repositories.base import (
    ActionRepository,
    ArtifactRepository,
    CheckpointRepository,
    RunRepository,
    SubAgentRunRepository,
    TaskRepository,
)


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._tasks: dict[UUID, Task] = {}

    def create(self, task: Task) -> Task:
        self._tasks[task.task_id] = task
        return task

    def get(self, task_id: UUID) -> Task:
        return self._tasks[task_id]

    def update(self, task: Task) -> Task:
        self._tasks[task.task_id] = task
        return task

    def list(self) -> list[Task]:
        return list(self._tasks.values())


class InMemoryRunRepository(RunRepository):
    def __init__(self) -> None:
        self._runs: dict[UUID, Run] = {}

    def create(self, run: Run) -> Run:
        self._runs[run.run_id] = run
        return run

    def get(self, run_id: UUID) -> Run:
        return self._runs[run_id]

    def update(self, run: Run) -> Run:
        self._runs[run.run_id] = run
        return run

    def list_by_task(self, task_id: UUID) -> list[Run]:
        return [run for run in self._runs.values() if run.task_id == task_id]


class InMemoryCheckpointRepository(CheckpointRepository):
    def __init__(self) -> None:
        self._checkpoints: dict[UUID, Checkpoint] = {}

    def create(self, checkpoint: Checkpoint) -> Checkpoint:
        self._checkpoints[checkpoint.checkpoint_id] = checkpoint
        return checkpoint

    def get(self, checkpoint_id: UUID) -> Checkpoint:
        return self._checkpoints[checkpoint_id]

    def list_all(self) -> list[Checkpoint]:
        return list(self._checkpoints.values())

    def list_by_run(self, run_id: UUID) -> list[Checkpoint]:
        return [
            checkpoint for checkpoint in self._checkpoints.values() if checkpoint.run_id == run_id
        ]


class InMemoryArtifactRepository(ArtifactRepository):
    def __init__(self) -> None:
        self._artifacts: dict[UUID, Artifact] = {}

    def create(self, artifact: Artifact) -> Artifact:
        self._artifacts[artifact.artifact_id] = artifact
        return artifact

    def get(self, artifact_id: UUID) -> Artifact:
        return self._artifacts[artifact_id]

    def list_by_task(self, task_id: UUID) -> list[Artifact]:
        return [artifact for artifact in self._artifacts.values() if artifact.task_id == task_id]

    def list_versions(self, artifact_id: UUID) -> list[Artifact]:
        root = self._artifacts[artifact_id]
        candidates = [
            artifact
            for artifact in self._artifacts.values()
            if artifact.parent_artifact_id == root.artifact_id
            or artifact.artifact_id == root.artifact_id
        ]
        return sorted(candidates, key=lambda item: item.version)


class InMemoryActionRepository(ActionRepository):
    def __init__(self) -> None:
        self._actions: dict[UUID, Action] = {}

    def create(self, action: Action) -> Action:
        self._actions[action.action_id] = action
        return action

    def list_by_task(self, task_id: UUID) -> list[Action]:
        return [action for action in self._actions.values() if action.task_id == task_id]


class InMemorySubAgentRunRepository(SubAgentRunRepository):
    def __init__(self) -> None:
        self._subagents: dict[UUID, SubAgentRun] = {}

    def create(self, subagent_run: SubAgentRun) -> SubAgentRun:
        self._subagents[subagent_run.subagent_run_id] = subagent_run
        return subagent_run

    def update(self, subagent_run: SubAgentRun) -> SubAgentRun:
        self._subagents[subagent_run.subagent_run_id] = subagent_run
        return subagent_run

    def get(self, subagent_run_id: UUID) -> SubAgentRun:
        return self._subagents[subagent_run_id]

    def list_by_task(self, task_id: UUID) -> list[SubAgentRun]:
        return [
            subagent
            for subagent in self._subagents.values()
            if subagent.parent_task_id == task_id
        ]

    def list_by_run(self, run_id: UUID) -> list[SubAgentRun]:
        return [
            subagent for subagent in self._subagents.values() if subagent.parent_run_id == run_id
        ]
