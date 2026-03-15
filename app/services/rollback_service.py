from uuid import UUID

from app.domain.enums import ActionType, TaskStatus
from app.domain.models import Action, Checkpoint, Task
from app.events.models import EventType
from app.repositories.base import (
    ArtifactRepository,
    CheckpointRepository,
    RunRepository,
    TaskRepository,
)
from app.services.action_service import ActionService
from app.services.event_service import EventService
from app.workflows.interfaces import WorkflowEngine


class RollbackService:
    def __init__(
        self,
        workflow: WorkflowEngine,
        task_repo: TaskRepository,
        run_repo: RunRepository,
        checkpoint_repo: CheckpointRepository,
        artifact_repo: ArtifactRepository,
        action_service: ActionService,
        event_service: EventService,
    ) -> None:
        self._workflow = workflow
        self._task_repo = task_repo
        self._run_repo = run_repo
        self._checkpoint_repo = checkpoint_repo
        self._artifact_repo = artifact_repo
        self._action_service = action_service
        self._event_service = event_service

    def list_points(self, task_id: UUID) -> list[Checkpoint]:
        runs = self._run_repo.list_by_task(task_id)
        points: list[Checkpoint] = []
        for run in runs:
            points.extend(self._checkpoint_repo.list_by_run(run.run_id))
        return points

    def rollback(self, task: Task, checkpoint_id: UUID, reason: str, actor: str) -> Action:
        action_payload = {"checkpoint_id": str(checkpoint_id), "reason": reason}
        action = self._action_service.create_action(
            task,
            ActionType.rollback,
            action_payload,
            actor,
        )
        checkpoint = self._workflow.request_rollback(checkpoint_id, reason)
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=checkpoint.run_id,
            event_type=EventType.rollback_completed,
            payload={"checkpoint_id": str(checkpoint_id)},
        )
        return action

    def rollback_by_checkpoint(self, checkpoint_id: UUID, reason: str, actor: str) -> Checkpoint:
        checkpoint = self._checkpoint_repo.get(checkpoint_id)
        run = self._run_repo.get(checkpoint.run_id)
        task = self._task_repo.get(run.task_id)
        self.rollback(task, checkpoint_id, reason, actor)
        return checkpoint

    def rollback_artifact(self, artifact_id: UUID, reason: str, actor: str) -> Action:
        artifact = self._artifact_repo.get(artifact_id)
        task = self._task_repo.get(artifact.task_id)
        action_payload = {"artifact_id": str(artifact_id), "reason": reason}
        action = self._action_service.create_action(
            task,
            ActionType.rollback,
            action_payload,
            actor,
        )
        task.status = TaskStatus.rolled_back
        self._task_repo.update(task)
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=artifact.run_id,
            event_type=EventType.rollback_completed,
            payload={"artifact_id": str(artifact_id)},
        )
        return action
