from datetime import datetime, timezone
from uuid import UUID

from app.domain.enums import ActionType, TaskStatus
from app.domain.models import Task
from app.repositories.base import TaskRepository
from app.runtime.repository import RuntimeStateRepository
from app.services.action_service import ActionService


class HitlService:
    def __init__(
        self,
        runtime_repo: RuntimeStateRepository,
        action_service: ActionService,
        task_repo: TaskRepository,
    ) -> None:
        self._runtime_repo = runtime_repo
        self._action_service = action_service
        self._task_repo = task_repo

    def get_open_questions(self, task_id: UUID) -> list[str]:
        state = self._runtime_repo.get(task_id)
        return state.open_questions

    def get_approval_requests(self, task_id: UUID) -> list[dict]:
        state = self._runtime_repo.get(task_id)
        return state.approval_requests

    def submit_user_input(self, task: Task, inputs: list[dict], actor: str) -> None:
        state = self._runtime_repo.get(task.task_id)
        state.user_inputs.extend(inputs)
        state.need_user_input = False
        state.open_questions = []
        self._runtime_repo.update(state)
        self._action_service.create_action(
            task,
            ActionType.provide_input,
            {"inputs": inputs},
            actor,
        )
        task.status = TaskStatus.running
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)

    def submit_approval(self, task: Task, approvals: list[dict], actor: str) -> None:
        state = self._runtime_repo.get(task.task_id)
        state.approval_requests = []
        state.need_approval = False
        self._runtime_repo.update(state)
        self._action_service.create_action(
            task,
            ActionType.approve,
            {"approvals": approvals},
            actor,
        )
        task.status = TaskStatus.running
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)
