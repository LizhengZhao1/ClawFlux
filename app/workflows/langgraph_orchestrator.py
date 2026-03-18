from typing import Any
from uuid import uuid4

from langchain_core.messages import AIMessage
from langgraph.graph import END, StateGraph

from app.domain.enums import ArtifactType, SubAgentRole, SubAgentStatus, TaskType, ToolType
from app.domain.models import Artifact, Run, Task
from app.events.models import EventType
from app.llm.base import LLMClient
from app.prompts import get_prompt
from app.services.event_service import EventService
from app.services.subagent_service import SubAgentService
from app.tools.base import ToolClient
from app.tools.models import ToolRequest
from app.workflows.interfaces import WorkflowEngine
from app.workflows.state import AgentState
from app.workflows.subagent_orchestrator import OrchestrationResult


class LangGraphOrchestrator:
    def __init__(
        self,
        subagent_service: SubAgentService,
        workflow_engine: WorkflowEngine,
        tool_client: ToolClient,
        llm_client: LLMClient,
        event_service: EventService,
    ) -> None:
        self._subagent_service = subagent_service
        self._workflow_engine = workflow_engine
        self._tool_client = tool_client
        self._llm_client = llm_client
        self._event_service = event_service

    def run(
        self,
        task: Task,
        run: Run,
        task_type: TaskType,
        target_paths: list[str],
    ) -> OrchestrationResult:
        initial_state: AgentState = {
            "task": task,
            "run": run,
            "target_paths": target_paths,
            "artifacts": [],
            "subagent_ids": [],
            "messages": [],
            "tool_outputs": {},
            "approval_requests": [],
            "need_user_input": False,
            "need_approval": False,
        }

        if task_type == TaskType.file_organization:
            app = self._build_file_org_graph()
        elif task_type == TaskType.document_summary:
            app = self._build_doc_summary_graph()
        else:
            app = self._build_repo_graph()

        final_state = app.invoke(initial_state)

        return OrchestrationResult(
            artifacts=final_state["artifacts"],
            need_user_input=final_state["need_user_input"],
            need_approval=final_state["need_approval"],
            open_questions=[],
            approval_requests=final_state["approval_requests"],
        )

    def _build_file_org_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("planner", self._file_planner_node)
        workflow.add_node("scanner", self._file_scanner_node)

        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "scanner")
        workflow.add_edge("scanner", END)

        return workflow.compile()

    def _build_doc_summary_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("planner", self._doc_planner_node)
        workflow.add_node("researcher", self._doc_researcher_node)

        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "researcher")
        workflow.add_edge("researcher", END)

        return workflow.compile()

    def _build_repo_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("planner", self._repo_planner_node)
        workflow.add_node("terminal", self._repo_terminal_node)

        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "terminal")
        workflow.add_edge("terminal", END)

        return workflow.compile()

    def _file_planner_node(self, state: AgentState) -> dict[str, Any]:
        task = state["task"]
        run = state["run"]

        planner = self._subagent_service.create_subagent(
            task.task_id, run.run_id, "Planner", SubAgentRole.planner
        )
        self._record_subagent_start(task, run, planner.subagent_run_id)

        plan_summary = self._llm_client.generate_text(get_prompt("planner"))

        artifact = self._create_artifact(
            task, run, ArtifactType.todo_list, plan_summary
        )
        planner.output_artifact_ids.append(artifact.artifact_id)

        self._workflow_engine.create_checkpoint(run, node_name="planner")

        self._subagent_service.update_status(
            planner, SubAgentStatus.completed, "plan", "planning_done"
        )
        self._record_subagent_complete(task, run, planner.subagent_run_id)

        return {
            "artifacts": [artifact],
            "messages": [AIMessage(content=plan_summary)],
            "subagent_ids": [planner.subagent_run_id]
        }

    def _file_scanner_node(self, state: AgentState) -> dict[str, Any]:
        task = state["task"]
        run = state["run"]
        target_path = state["target_paths"][0]

        file_agent = self._subagent_service.create_subagent(
            task.task_id, run.run_id, "File Agent", SubAgentRole.file_agent
        )
        self._record_subagent_start(task, run, file_agent.subagent_run_id)

        tool_req = ToolRequest(tool_type=ToolType.list_directory, payload={"path": target_path})
        self._tool_client.execute(tool_req)

        file_plan = self._llm_client.generate_text(get_prompt("file_classification"))

        artifact = self._create_artifact(
            task, run, ArtifactType.file_operation_plan, file_plan
        )
        file_agent.output_artifact_ids.append(artifact.artifact_id)

        self._workflow_engine.create_checkpoint(run, node_name="file_agent")

        file_agent.need_approval = True
        file_agent.status = SubAgentStatus.waiting_approval
        self._subagent_service.update_status(
            file_agent, SubAgentStatus.waiting_approval, "approval", "awaiting_approval"
        )

        return {
            "artifacts": [artifact],
            "messages": [AIMessage(content=file_plan)],
            "subagent_ids": [file_agent.subagent_run_id],
            "need_approval": True,
            "approval_requests": [{"type": "file_operation", "target_path": target_path}]
        }

    def _doc_planner_node(self, state: AgentState) -> dict[str, Any]:
        return self._file_planner_node(state)

    def _doc_researcher_node(self, state: AgentState) -> dict[str, Any]:
        task = state["task"]
        run = state["run"]
        target_path = state["target_paths"][0]

        researcher = self._subagent_service.create_subagent(
            task.task_id, run.run_id, "Research Agent", SubAgentRole.research
        )
        self._record_subagent_start(task, run, researcher.subagent_run_id)

        self._tool_client.execute(
            ToolRequest(tool_type=ToolType.list_directory, payload={"path": target_path})
        )

        summary = self._llm_client.generate_text(get_prompt("document_summarizer"))
        artifact = self._create_artifact(task, run, ArtifactType.document_summary, summary)

        self._workflow_engine.create_checkpoint(run, node_name="research_agent")
        researcher.output_artifact_ids.append(artifact.artifact_id)

        self._subagent_service.update_status(
            researcher, SubAgentStatus.completed, "summarize", "summary_done"
        )
        self._record_subagent_complete(task, run, researcher.subagent_run_id)

        return {
            "artifacts": [artifact],
            "messages": [AIMessage(content=summary)],
            "subagent_ids": [researcher.subagent_run_id]
        }

    def _repo_planner_node(self, state: AgentState) -> dict[str, Any]:
        return self._file_planner_node(state)

    def _repo_terminal_node(self, state: AgentState) -> dict[str, Any]:
        task = state["task"]
        run = state["run"]
        repo_path = state["target_paths"][0]

        terminal = self._subagent_service.create_subagent(
            task.task_id, run.run_id, "Terminal Agent", SubAgentRole.terminal
        )
        self._record_subagent_start(task, run, terminal.subagent_run_id)

        tool_res = self._tool_client.execute(
            ToolRequest(
                tool_type=ToolType.run_tests,
                payload={"path": repo_path},
                requires_approval=True
            )
        )

        diagnosis = self._llm_client.generate_text(get_prompt("repo_diagnosis"))
        artifact = self._create_artifact(task, run, ArtifactType.repo_analysis_report, diagnosis)

        self._workflow_engine.create_checkpoint(run, node_name="terminal_agent")
        terminal.output_artifact_ids.append(artifact.artifact_id)

        terminal.need_approval = tool_res.requires_approval
        status = SubAgentStatus.completed
        if tool_res.requires_approval:
            status = SubAgentStatus.waiting_approval
        terminal.status = status

        self._subagent_service.update_status(terminal, status, "diagnose", "diagnosis_done")
        if not tool_res.requires_approval:
            self._record_subagent_complete(task, run, terminal.subagent_run_id)

        approval_requests: list[dict[str, str]] = []
        if tool_res.requires_approval:
            approval_requests = [{"type": "run_tests", "path": repo_path}]

        return {
            "artifacts": [artifact],
            "messages": [AIMessage(content=diagnosis)],
            "subagent_ids": [terminal.subagent_run_id],
            "need_approval": tool_res.requires_approval,
            "approval_requests": approval_requests,
        }

    def _record_subagent_start(self, task, run, subagent_id):
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_started,
            payload={"subagent_run_id": str(subagent_id)},
        )

    def _record_subagent_complete(self, task, run, subagent_id):
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(subagent_id)},
        )

    def _create_artifact(self, task, run, type_, summary):
        artifact = Artifact(
            artifact_id=uuid4(),
            task_id=task.task_id,
            run_id=run.run_id,
            artifact_type=type_,
            version=1,
            parent_artifact_id=None,
            summary=summary,
            content_ref=f"artifact:{task.task_id}:{type_.value}",
            status="generated",
        )
        return self._workflow_engine.create_artifact(run, artifact)
