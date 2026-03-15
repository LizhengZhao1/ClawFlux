from datetime import datetime, timezone

from app.domain.enums import RunStatus, Stage, TaskStatus, TaskType
from app.domain.models import Task
from app.events.models import EventType
from app.repositories.base import RunRepository, TaskRepository
from app.runtime.repository import RuntimeStateRepository
from app.runtime.state import RuntimeState
from app.services.event_service import EventService
from app.workflows.interfaces import WorkflowEngine
from app.workflows.subagent_orchestrator import SubAgentOrchestrator


class WorkflowService:
    def __init__(
        self,
        workflow_engine: WorkflowEngine,
        task_repo: TaskRepository,
        event_service: EventService,
        run_repo: RunRepository,
        runtime_repo: RuntimeStateRepository,
        subagent_orchestrator: SubAgentOrchestrator,
    ) -> None:
        self._workflow_engine = workflow_engine
        self._task_repo = task_repo
        self._event_service = event_service
        self._run_repo = run_repo
        self._runtime_repo = runtime_repo
        self._subagent_orchestrator = subagent_orchestrator

    def execute_task(self, task: Task, target_paths: list[str] | None = None) -> None:
        run = self._workflow_engine.start_task(task)
        task_type = self._resolve_task_type(task.type)
        state = RuntimeState(
            task_id=task.task_id,
            run_id=run.run_id,
            thread_id=run.thread_id,
            user_goal=task.goal,
            task_type=task_type,
            task_plan=[],
            active_subagent_ids=[],
            pending_subagent_ids=[],
            completed_subagent_ids=[],
            failed_subagent_ids=[],
            status=task.status,
            current_stage=task.current_stage,
            current_node=task.current_node,
            progress=task.progress,
            next_action="",
            need_user_input=False,
            need_approval=False,
            open_questions=[],
            approval_requests=[],
            user_inputs=[],
            target_paths=target_paths or [],
            selected_tools=[],
            command_requests=[],
            file_operation_plan=[],
            artifact_ids=[],
            current_artifact_id=None,
            current_artifact_summary=None,
            latest_checkpoint_id=None,
            resumable=False,
            resume_from_checkpoint_id=None,
        )
        self._runtime_repo.create(state)
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.stage_changed,
            payload={"stage": Stage.planning.value},
        )
        result = self._subagent_orchestrator.run(task, run, task_type, state.target_paths)
        state.need_user_input = result.need_user_input
        state.need_approval = result.need_approval
        state.open_questions = result.open_questions
        state.approval_requests = result.approval_requests
        state.artifact_ids = [artifact.artifact_id for artifact in result.artifacts]
        state.current_artifact_id = state.artifact_ids[-1] if state.artifact_ids else None
        state.current_artifact_summary = (
            result.artifacts[-1].summary if result.artifacts else None
        )
        self._runtime_repo.update(state)
        if state.need_user_input:
            task.status = TaskStatus.waiting_for_input
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id,
                event_type=EventType.waiting_for_input,
                payload={"questions": state.open_questions},
            )
        elif state.need_approval:
            task.status = TaskStatus.waiting_for_approval
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id,
                event_type=EventType.waiting_for_approval,
                payload={"requests": state.approval_requests},
            )
        else:
            task.status = TaskStatus.completed
            task.current_stage = Stage.finalizing
            task.current_node = "completed"
            task.progress = 1.0
        task.updated_at = datetime.now(timezone.utc)
        self._task_repo.update(task)
        if task.status == TaskStatus.completed:
            run.run_status = RunStatus.completed
            run.ended_at = datetime.now(timezone.utc)
            self._run_repo.update(run)
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id,
                event_type=EventType.task_completed,
                payload={"artifact_ids": [str(item) for item in state.artifact_ids]},
            )

    def _resolve_task_type(self, value: str) -> TaskType:
        try:
            return TaskType(value)
        except ValueError:
            return TaskType.file_organization
