from datetime import datetime, timezone
from uuid import uuid4

from app.domain.enums import ActionType, RiskLevel, RunStatus, Stage, TaskStatus
from app.domain.models import Run, Task
from app.events.bus import InMemoryEventBus
from app.repositories.in_memory import (
    InMemoryActionRepository,
    InMemoryRunRepository,
    InMemoryTaskRepository,
)
from app.services.action_service import ActionService
from app.services.event_service import EventService


def test_pause_and_resume() -> None:
    task_repo = InMemoryTaskRepository()
    run_repo = InMemoryRunRepository()
    action_repo = InMemoryActionRepository()
    event_service = EventService(InMemoryEventBus())
    service = ActionService(action_repo, task_repo, run_repo, event_service)

    task = Task(
        task_id=uuid4(),
        title="T",
        goal="G",
        type="prd",
        status=TaskStatus.running,
        current_stage=Stage.planning,
        current_node="init",
        progress=0.1,
        risk_level=RiskLevel.low,
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    run = Run(
        run_id=uuid4(),
        task_id=task.task_id,
        thread_id="thread",
        graph_version="v0",
        run_status=RunStatus.active,
        started_at=datetime.now(timezone.utc),
        ended_at=None,
        resume_from_checkpoint_id=None,
    )
    task_repo.create(task)
    run_repo.create(run)

    service.create_action(task, ActionType.pause, {}, "user")
    assert task.status == TaskStatus.paused
    assert run.run_status == RunStatus.paused

    service.create_action(task, ActionType.resume, {}, "user")
    assert task.status == TaskStatus.running
    assert run.run_status == RunStatus.active
