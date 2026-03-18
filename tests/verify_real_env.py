from datetime import datetime, timezone
from uuid import uuid4

from app.core.config import settings
from app.domain.enums import Stage, TaskStatus, TaskType
from app.domain.models import Run, Task
from app.events.bus import InMemoryEventBus
from app.llm.factory import build_llm_client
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


def verify_real_env():
    print(f"🔌 Connecting to LLM Provider: {settings.llm_provider}")
    print(f"🤖 Model: {settings.llm_model}")
    print(f"🔗 Base URL: {settings.llm_base_url}")

    run_repo = InMemoryRunRepository()
    checkpoint_repo = InMemoryCheckpointRepository()
    artifact_repo = InMemoryArtifactRepository()
    subagent_repo = InMemorySubAgentRunRepository()
    event_bus = InMemoryEventBus()

    event_service = EventService(event_bus)
    subagent_service = SubAgentService(subagent_repo, event_service)
    workflow_engine = StubWorkflowEngine(run_repo, checkpoint_repo, artifact_repo, event_bus)

    try:
        real_llm_client = build_llm_client(settings)
        print("\n💬 Sending test prompt to LLM...")
        response = real_llm_client.generate_text("Say 'Hello, World!' if you can hear me.")
        print(f"✅ LLM Response: {response}")
    except Exception as e:
        print(f"❌ Failed to connect to LLM: {e}")
        return

    tool_client = FakeToolClient()

    orchestrator = LangGraphOrchestrator(
        subagent_service=subagent_service,
        workflow_engine=workflow_engine,
        tool_client=tool_client,
        llm_client=real_llm_client,
        event_service=event_service
    )

    task_id = uuid4()
    run_id = uuid4()
    task = Task(
        task_id=task_id,
        title="Environment Verification Task",
        goal="Verify that the local LLM can plan a simple file organization task.",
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
        thread_id="test-thread-real",
        graph_version="v1",
        run_status="active",
        started_at=datetime.now(timezone.utc),
        ended_at=None,
        resume_from_checkpoint_id=None
    )

    print("\n🚀 Starting LangGraph Orchestration (Real LLM)...")
    try:
        result = orchestrator.run(
            task=task,
            run=run,
            task_type=TaskType.file_organization,
            target_paths=["/tmp/test-env-verification"]
        )

        print("\n✨ Orchestration Completed Successfully!")
        print(f"📦 Artifacts Generated: {len(result.artifacts)}")
        for i, artifact in enumerate(result.artifacts):
            print(f"  [{i+1}] Type: {artifact.artifact_type}")
            print(f"      Summary: {artifact.summary[:100]}...")

        if len(result.artifacts) > 0:
            print("\n🎉 Backend Environment (Ollama + LangGraph) is READY!")
        else:
            print("\n⚠️  Orchestrator ran but produced no artifacts. Check logs.")

    except Exception as e:
        print(f"\n❌ Orchestration Failed: {e}")

if __name__ == "__main__":
    verify_real_env()
