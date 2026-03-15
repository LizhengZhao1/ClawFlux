from datetime import datetime, timezone
from uuid import uuid4

from app.domain.enums import ArtifactType, RiskLevel, RunStatus, Stage, TaskStatus, TaskType
from app.domain.models import Run, Task
from app.events.bus import InMemoryEventBus
from app.llm.providers.fake import FakeLLMClient
from app.repositories.in_memory import (
    InMemoryArtifactRepository,
    InMemoryCheckpointRepository,
    InMemoryRunRepository,
    InMemorySubAgentRunRepository,
)
from app.services.event_service import EventService
from app.services.subagent_service import SubAgentService
from app.tools.fake import FakeToolClient
from app.workflows.orchestrator import StubWorkflowEngine
from app.workflows.subagent_orchestrator import SubAgentOrchestrator


def test_file_task_requires_approval() -> None:
    task = Task(
        task_id=uuid4(),
        title="File Task",
        goal="Organize files",
        type=TaskType.file_organization.value,
        status=TaskStatus.running,
        current_stage=Stage.planning,
        current_node="init",
        progress=0.0,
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
    event_bus = InMemoryEventBus()
    event_service = EventService(event_bus)
    subagent_repo = InMemorySubAgentRunRepository()
    subagent_service = SubAgentService(subagent_repo, event_service)
    workflow = StubWorkflowEngine(
        InMemoryRunRepository(),
        InMemoryCheckpointRepository(),
        InMemoryArtifactRepository(),
        event_bus,
    )
    orchestrator = SubAgentOrchestrator(
        subagent_service,
        workflow,
        FakeToolClient(),
        FakeLLMClient("model"),
        event_service,
    )
    result = orchestrator.run(task, run, TaskType.file_organization, ["./"])
    assert result.need_approval is True


def test_missing_target_path_requires_input() -> None:
    task = Task(
        task_id=uuid4(),
        title="Doc Task",
        goal="Summarize docs",
        type=TaskType.document_summary.value,
        status=TaskStatus.running,
        current_stage=Stage.planning,
        current_node="init",
        progress=0.0,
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
    event_bus = InMemoryEventBus()
    event_service = EventService(event_bus)
    subagent_repo = InMemorySubAgentRunRepository()
    subagent_service = SubAgentService(subagent_repo, event_service)
    workflow = StubWorkflowEngine(
        InMemoryRunRepository(),
        InMemoryCheckpointRepository(),
        InMemoryArtifactRepository(),
        event_bus,
    )
    orchestrator = SubAgentOrchestrator(
        subagent_service,
        workflow,
        FakeToolClient(),
        FakeLLMClient("model"),
        event_service,
    )
    result = orchestrator.run(task, run, TaskType.document_summary, [])
    assert result.need_user_input is True


def test_document_summary_artifacts() -> None:
    task = Task(
        task_id=uuid4(),
        title="Doc Task",
        goal="Summarize docs",
        type=TaskType.document_summary.value,
        status=TaskStatus.running,
        current_stage=Stage.planning,
        current_node="init",
        progress=0.0,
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
    event_bus = InMemoryEventBus()
    event_service = EventService(event_bus)
    subagent_repo = InMemorySubAgentRunRepository()
    subagent_service = SubAgentService(subagent_repo, event_service)
    workflow = StubWorkflowEngine(
        InMemoryRunRepository(),
        InMemoryCheckpointRepository(),
        InMemoryArtifactRepository(),
        event_bus,
    )
    orchestrator = SubAgentOrchestrator(
        subagent_service,
        workflow,
        FakeToolClient(),
        FakeLLMClient("model"),
        event_service,
    )
    result = orchestrator.run(task, run, TaskType.document_summary, ["./"])
    types = {artifact.artifact_type for artifact in result.artifacts}
    assert types.issuperset({ArtifactType.document_summary, ArtifactType.todo_list})
