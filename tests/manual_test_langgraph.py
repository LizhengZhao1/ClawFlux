from datetime import datetime, timezone
from uuid import uuid4

from app.domain.enums import Stage, TaskStatus, TaskType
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
from app.workflows.langgraph_orchestrator import LangGraphOrchestrator
from app.workflows.orchestrator import StubWorkflowEngine


def test_langgraph_orchestrator_wiring():
    print("Setting up dependencies...")
    run_repo = InMemoryRunRepository()
    checkpoint_repo = InMemoryCheckpointRepository()
    artifact_repo = InMemoryArtifactRepository()
    subagent_repo = InMemorySubAgentRunRepository()
    event_bus = InMemoryEventBus()

    event_service = EventService(event_bus)
    subagent_service = SubAgentService(subagent_repo, event_service)
    workflow_engine = StubWorkflowEngine(run_repo, checkpoint_repo, artifact_repo, event_bus)

    tool_client = FakeToolClient()
    llm_client = FakeLLMClient(model="test-model")

    orchestrator = LangGraphOrchestrator(
        subagent_service=subagent_service,
        workflow_engine=workflow_engine,
        tool_client=tool_client,
        llm_client=llm_client,
        event_service=event_service
    )

    task_id = uuid4()
    run_id = uuid4()
    task = Task(
        task_id=task_id,
        title="Test Task",
        goal="Test Goal",
        type=TaskType.file_organization.value,
        status=TaskStatus.running,
        current_stage=Stage.planning,
        current_node="init",
        progress=0.0,
        risk_level="low",
        created_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc)
    )
    run = Run(
        run_id=run_id,
        task_id=task_id,
        thread_id="test-thread",
        graph_version="v1",
        run_status="active",
        started_at=datetime.now(timezone.utc),
        ended_at=None,
        resume_from_checkpoint_id=None
    )

    print("Running orchestrator for File Organization task...")
    result = orchestrator.run(
        task=task,
        run=run,
        task_type=TaskType.file_organization,
        target_paths=["/tmp/test"]
    )

    print("\nOrchestration Result:")
    print(f"Artifacts count: {len(result.artifacts)}")
    for a in result.artifacts:
        print(f"  - {a.artifact_type}: {a.summary}")
    print(f"Need User Input: {result.need_user_input}")
    print(f"Need Approval: {result.need_approval}")
    print(f"Approval Requests: {result.approval_requests}")

    assert len(result.artifacts) == 2, (
        f"Should have generated 2 artifacts, got {len(result.artifacts)}"
    )
    assert result.need_approval is True, "Should ask for approval"
    assert len(result.approval_requests) == 1, "Should have 1 approval request"

    print("\n✅ LangGraph Orchestrator wiring test passed!")

if __name__ == "__main__":
    test_langgraph_orchestrator_wiring()
