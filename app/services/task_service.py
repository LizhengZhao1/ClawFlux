from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.enums import RiskLevel, Stage, TaskStatus
from app.domain.models import Task
from app.events.models import EventType
from app.repositories.base import TaskRepository
from app.services.event_service import EventService
from app.services.workflow_service import WorkflowService


class TaskService:
    def __init__(
        self,
        task_repo: TaskRepository,
        workflow_service: WorkflowService,
        event_service: EventService,
    ) -> None:
        self._task_repo = task_repo
        self._workflow_service = workflow_service
        self._event_service = event_service

    def create_task(self, title: str, goal: str, type_value: str) -> Task:
        now = datetime.now(timezone.utc)
        task = Task(
            task_id=uuid4(),
            title=title,
            goal=goal,
            type=type_value,
            status=TaskStatus.queued,
            current_stage=Stage.planning,
            current_node="init",
            progress=0.0,
            risk_level=RiskLevel.medium,
            created_at=now,
            updated_at=now,
        )
        self._task_repo.create(task)
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=None,
            event_type=EventType.task_created,
            payload={"task_id": str(task.task_id)},
        )
        task.status = TaskStatus.running
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)
        self._workflow_service.execute_task(task, target_paths=["."])
        return task

    def create_local_task(
        self,
        title: str,
        goal: str,
        type_value: str,
        target_paths: list[str],
    ) -> Task:
        now = datetime.now(timezone.utc)
        task = Task(
            task_id=uuid4(),
            title=title,
            goal=goal,
            type=type_value,
            status=TaskStatus.queued,
            current_stage=Stage.planning,
            current_node="init",
            progress=0.0,
            risk_level=RiskLevel.medium,
            created_at=now,
            updated_at=now,
        )
        self._task_repo.create(task)
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=None,
            event_type=EventType.task_created,
            payload={"task_id": str(task.task_id)},
        )
        task.status = TaskStatus.running
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)
        self._workflow_service.execute_task(task, target_paths=target_paths)
        return task

    def get_task(self, task_id: UUID) -> Task:
        return self._task_repo.get(task_id)
