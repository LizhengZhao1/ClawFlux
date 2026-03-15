from app.domain.enums import TaskStatus
from app.events.bus import InMemoryEventBus
from app.llm.providers.fake import FakeLLMClient
from app.repositories.in_memory import (
    InMemoryArtifactRepository,
    InMemoryCheckpointRepository,
    InMemoryRunRepository,
    InMemorySubAgentRunRepository,
    InMemoryTaskRepository,
)
from app.runtime.repository import InMemoryRuntimeStateRepository
from app.services.event_service import EventService
from app.services.subagent_service import SubAgentService
from app.services.task_service import TaskService
from app.services.workflow_service import WorkflowService
from app.tools.fake import FakeToolClient
from app.workflows.orchestrator import StubWorkflowEngine
from app.workflows.subagent_orchestrator import SubAgentOrchestrator


def test_create_task() -> None:
    task_repo = InMemoryTaskRepository()
    run_repo = InMemoryRunRepository()
    checkpoint_repo = InMemoryCheckpointRepository()
    artifact_repo = InMemoryArtifactRepository()
    subagent_repo = InMemorySubAgentRunRepository()
    event_bus = InMemoryEventBus()
    workflow = StubWorkflowEngine(run_repo, checkpoint_repo, artifact_repo, event_bus)
    event_service = EventService(event_bus)
    runtime_repo = InMemoryRuntimeStateRepository()
    subagent_service = SubAgentService(subagent_repo, event_service)
    orchestrator = SubAgentOrchestrator(
        subagent_service,
        workflow,
        FakeToolClient(),
        FakeLLMClient("model"),
        event_service,
    )
    workflow_service = WorkflowService(
        workflow,
        task_repo,
        event_service,
        run_repo,
        runtime_repo,
        orchestrator,
    )
    service = TaskService(task_repo, workflow_service, event_service)

    task = service.create_task("T", "G", "prd")

    assert task.status in {TaskStatus.completed, TaskStatus.waiting_for_approval}
    assert task_repo.get(task.task_id).task_id == task.task_id
