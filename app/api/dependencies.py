from app.core.config import settings
from app.events.bus import InMemoryEventBus
from app.llm.factory import build_llm_client
from app.repositories.in_memory import (
    InMemoryActionRepository,
    InMemoryArtifactRepository,
    InMemoryCheckpointRepository,
    InMemoryRunRepository,
    InMemorySubAgentRunRepository,
    InMemoryTaskRepository,
)
from app.runtime.repository import InMemoryRuntimeStateRepository
from app.services.action_service import ActionService
from app.services.event_service import EventService
from app.services.hitl_service import HitlService
from app.services.result_service import ResultService
from app.services.rollback_service import RollbackService
from app.services.subagent_service import SubAgentService
from app.services.task_query_service import TaskQueryService
from app.services.task_service import TaskService
from app.services.workflow_service import WorkflowService
from app.tools.local import LocalToolClient
from app.workflows.langgraph_orchestrator import LangGraphOrchestrator
from app.workflows.orchestrator import StubWorkflowEngine

task_repo = InMemoryTaskRepository()
run_repo = InMemoryRunRepository()
checkpoint_repo = InMemoryCheckpointRepository()
artifact_repo = InMemoryArtifactRepository()
action_repo = InMemoryActionRepository()
subagent_repo = InMemorySubAgentRunRepository()
event_bus = InMemoryEventBus()
runtime_repo = InMemoryRuntimeStateRepository()
workflow = StubWorkflowEngine(run_repo, checkpoint_repo, artifact_repo, event_bus)
event_service = EventService(event_bus)
llm_client = build_llm_client(settings, role="planner")
tool_client = LocalToolClient()
subagent_service = SubAgentService(subagent_repo, event_service)
subagent_orchestrator = LangGraphOrchestrator(
    subagent_service,
    workflow,
    tool_client,
    llm_client,
    event_service,
)
workflow_service = WorkflowService(
    workflow,
    task_repo,
    event_service,
    run_repo,
    runtime_repo,
    subagent_orchestrator,
)
action_service = ActionService(action_repo, task_repo, run_repo, event_service)
hitl_service = HitlService(runtime_repo, action_service, task_repo)
task_query_service = TaskQueryService(
    task_repo,
    run_repo,
    checkpoint_repo,
    artifact_repo,
    subagent_repo,
    event_bus,
)

task_service = TaskService(task_repo, workflow_service, event_service)
result_service = ResultService(artifact_repo)
rollback_service = RollbackService(
    workflow,
    task_repo,
    run_repo,
    checkpoint_repo,
    artifact_repo,
    action_service,
    event_service,
)
