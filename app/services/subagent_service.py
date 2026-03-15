from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.enums import SubAgentRole, SubAgentStatus
from app.domain.models import SubAgentRun
from app.events.models import EventType
from app.repositories.base import SubAgentRunRepository
from app.services.event_service import EventService


class SubAgentService:
    def __init__(self, repo: SubAgentRunRepository, event_service: EventService) -> None:
        self._repo = repo
        self._event_service = event_service

    def create_subagent(
        self,
        parent_task_id: UUID,
        parent_run_id: UUID,
        agent_name: str,
        agent_role: SubAgentRole,
    ) -> SubAgentRun:
        now = datetime.now(timezone.utc)
        subagent = SubAgentRun(
            subagent_run_id=uuid4(),
            parent_task_id=parent_task_id,
            parent_run_id=parent_run_id,
            agent_name=agent_name,
            agent_role=agent_role,
            status=SubAgentStatus.pending,
            current_step="init",
            current_action="",
            assigned_input=None,
            output_artifact_ids=[],
            need_user_input=False,
            need_approval=False,
            error_message=None,
            started_at=now,
            updated_at=now,
        )
        self._repo.create(subagent)
        self._event_service.record_event(
            task_id=parent_task_id,
            run_id=parent_run_id,
            event_type=EventType.subagent_assigned,
            payload={"subagent_run_id": str(subagent.subagent_run_id), "role": agent_role.value},
        )
        return subagent

    def update_status(
        self,
        subagent: SubAgentRun,
        status: SubAgentStatus,
        current_step: str,
        current_action: str,
    ) -> SubAgentRun:
        subagent.status = status
        subagent.current_step = current_step
        subagent.current_action = current_action
        subagent.updated_at = datetime.now(timezone.utc)
        self._repo.update(subagent)
        self._event_service.record_event(
            task_id=subagent.parent_task_id,
            run_id=subagent.parent_run_id,
            event_type=EventType.subagent_progress_updated,
            payload={
                "subagent_run_id": str(subagent.subagent_run_id),
                "status": status.value,
                "current_step": current_step,
                "current_action": current_action,
            },
        )
        return subagent

    def list_by_task(self, task_id: UUID) -> list[SubAgentRun]:
        return self._repo.list_by_task(task_id)

    def list_by_run(self, run_id: UUID) -> list[SubAgentRun]:
        return self._repo.list_by_run(run_id)

    def get(self, subagent_run_id: UUID) -> SubAgentRun:
        return self._repo.get(subagent_run_id)
