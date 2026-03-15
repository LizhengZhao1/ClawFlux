from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.enums import ActionType, RunStatus, TaskStatus
from app.domain.models import Action, Run, Task
from app.events.models import EventType
from app.repositories.base import ActionRepository, RunRepository, TaskRepository
from app.services.event_service import EventService


class ActionService:
    def __init__(
        self,
        action_repo: ActionRepository,
        task_repo: TaskRepository,
        run_repo: RunRepository,
        event_service: EventService,
    ) -> None:
        self._action_repo = action_repo
        self._task_repo = task_repo
        self._run_repo = run_repo
        self._event_service = event_service

    def create_action(
        self,
        task: Task,
        action_type: ActionType,
        payload: dict,
        actor: str,
    ) -> Action:
        run = self._select_run(task.task_id)
        action = Action(
            action_id=uuid4(),
            task_id=task.task_id,
            run_id=run.run_id if run else None,
            actor=actor,
            action_type=action_type,
            payload=payload,
            created_at=datetime.now(timezone.utc),
        )
        self._action_repo.create(action)
        self._apply_action(task, run, action_type)
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)
        if run is not None:
            self._run_repo.update(run)
        self._emit_action_event(task, run, action_type, payload)
        return action

    def _apply_action(self, task: Task, run: Run | None, action_type: ActionType) -> None:
        if action_type == ActionType.pause:
            task.status = TaskStatus.paused
            if run is not None:
                run.run_status = RunStatus.paused
        elif action_type == ActionType.resume:
            task.status = TaskStatus.running
            if run is not None:
                run.run_status = RunStatus.active
        elif action_type == ActionType.rollback:
            task.status = TaskStatus.rolled_back
            if run is not None:
                run.run_status = RunStatus.paused
        elif action_type == ActionType.approve:
            task.status = TaskStatus.running
        elif action_type == ActionType.provide_input:
            task.status = TaskStatus.running

    def _emit_action_event(
        self,
        task: Task,
        run: Run | None,
        action_type: ActionType,
        payload: dict,
    ) -> None:
        if action_type == ActionType.rollback:
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id if run else None,
                event_type=EventType.rollback_requested,
                payload=payload,
            )
        if action_type == ActionType.provide_input:
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id if run else None,
                event_type=EventType.waiting_for_input,
                payload={"input_provided": True},
            )

    def _select_run(self, task_id: UUID) -> Run | None:
        runs = self._run_repo.list_by_task(task_id)
        if not runs:
            return None
        return max(runs, key=lambda run: run.started_at)
