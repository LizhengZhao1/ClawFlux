from dataclasses import dataclass
from uuid import UUID

from app.domain.enums import SubAgentStatus, TaskStatus
from app.domain.models import Artifact, Checkpoint, Run, SubAgentRun, Task
from app.events.bus import InMemoryEventBus
from app.repositories.base import (
    ArtifactRepository,
    CheckpointRepository,
    RunRepository,
    SubAgentRunRepository,
    TaskRepository,
)


@dataclass
class TaskSummaryData:
    task: Task
    needs_user_input: bool
    needs_approval: bool
    has_rollback_points: bool
    active_subagent_count: int


@dataclass
class TaskDetailData:
    task: Task
    current_run: Run | None
    timeline: list
    rollback_points: list[Checkpoint]
    artifacts: list[Artifact]
    subagents: list[SubAgentRun]
    needs_user_input: bool
    needs_approval: bool


class TaskQueryService:
    def __init__(
        self,
        task_repo: TaskRepository,
        run_repo: RunRepository,
        checkpoint_repo: CheckpointRepository,
        artifact_repo: ArtifactRepository,
        subagent_repo: SubAgentRunRepository,
        event_bus: InMemoryEventBus,
    ) -> None:
        self._task_repo = task_repo
        self._run_repo = run_repo
        self._checkpoint_repo = checkpoint_repo
        self._artifact_repo = artifact_repo
        self._subagent_repo = subagent_repo
        self._event_bus = event_bus

    def list_tasks(self, status: TaskStatus | None) -> list[TaskSummaryData]:
        tasks = self._task_repo.list()
        if status is not None:
            tasks = [task for task in tasks if task.status == status]
        return [self._build_summary(task) for task in tasks]

    def get_detail(self, task_id: UUID) -> TaskDetailData:
        task = self._task_repo.get(task_id)
        runs = self._run_repo.list_by_task(task_id)
        current_run = max(runs, key=lambda run: run.started_at) if runs else None
        rollback_points = self._list_rollback_points(task_id)
        artifacts = self._artifact_repo.list_by_task(task_id)
        timeline = self._event_bus.list_by_task(task_id)
        subagents = self._subagent_repo.list_by_task(task_id)
        needs_user_input = task.status == TaskStatus.waiting_for_input
        needs_approval = task.status == TaskStatus.waiting_for_approval
        return TaskDetailData(
            task=task,
            current_run=current_run,
            timeline=timeline,
            rollback_points=rollback_points,
            artifacts=artifacts,
            subagents=subagents,
            needs_user_input=needs_user_input,
            needs_approval=needs_approval,
        )

    def _build_summary(self, task: Task) -> TaskSummaryData:
        rollback_points = self._list_rollback_points(task.task_id)
        subagents = self._subagent_repo.list_by_task(task.task_id)
        active_statuses = {
            SubAgentStatus.pending,
            SubAgentStatus.running,
            SubAgentStatus.waiting_input,
            SubAgentStatus.waiting_approval,
            SubAgentStatus.blocked,
        }
        active_subagent_count = sum(1 for item in subagents if item.status in active_statuses)
        return TaskSummaryData(
            task=task,
            needs_user_input=task.status == TaskStatus.waiting_for_input,
            needs_approval=task.status == TaskStatus.waiting_for_approval,
            has_rollback_points=bool(rollback_points),
            active_subagent_count=active_subagent_count,
        )

    def _list_rollback_points(self, task_id: UUID) -> list[Checkpoint]:
        runs = self._run_repo.list_by_task(task_id)
        checkpoints: list[Checkpoint] = []
        for run in runs:
            checkpoints.extend(self._checkpoint_repo.list_by_run(run.run_id))
        return checkpoints
