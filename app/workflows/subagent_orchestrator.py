from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.enums import ArtifactType, SubAgentRole, SubAgentStatus, TaskType, ToolType
from app.domain.models import Artifact, Run, Task
from app.events.models import EventType
from app.llm.base import LLMClient
from app.prompts import get_prompt
from app.services.event_service import EventService
from app.services.subagent_service import SubAgentService
from app.tools.base import ToolClient
from app.tools.models import ToolRequest, ToolResult
from app.workflows.interfaces import WorkflowEngine


@dataclass
class OrchestrationResult:
    artifacts: list[Artifact]
    need_user_input: bool
    need_approval: bool
    open_questions: list[str]
    approval_requests: list[dict]


class SubAgentOrchestrator:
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
        if not target_paths:
            return OrchestrationResult(
                artifacts=[],
                need_user_input=True,
                need_approval=False,
                open_questions=["target_paths is required"],
                approval_requests=[],
            )
        if task_type == TaskType.file_organization:
            return self._run_file_task(task, run, target_paths)
        if task_type == TaskType.document_summary:
            return self._run_document_task(task, run, target_paths)
        return self._run_repo_task(task, run, target_paths[0])

    def _run_file_task(self, task: Task, run: Run, target_paths: list[str]) -> OrchestrationResult:
        planner = self._create_subagent(task, run, "Planner", SubAgentRole.planner)
        plan_summary = self._llm_client.generate_text(get_prompt("planner"))
        plan_artifact = self._create_artifact(task, run, ArtifactType.todo_list, plan_summary)
        self._workflow_engine.create_checkpoint(run, node_name="planner")
        planner.output_artifact_ids.append(plan_artifact.artifact_id)
        planner.status = SubAgentStatus.completed
        planner.updated_at = datetime.now(timezone.utc)
        self._subagent_service.update_status(planner, planner.status, "plan", "planning_done")
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(planner.subagent_run_id)},
        )

        file_agent = self._create_subagent(task, run, "File Agent", SubAgentRole.file_agent)
        tool_result = self._execute_tool(
            task,
            run,
            file_agent.subagent_run_id,
            ToolRequest(tool_type=ToolType.list_directory, payload={"path": target_paths[0]}),
        )
        file_plan = self._llm_client.generate_text(get_prompt("file_classification"))
        file_plan_artifact = self._create_artifact(
            task,
            run,
            ArtifactType.file_operation_plan,
            file_plan,
        )
        self._workflow_engine.create_checkpoint(run, node_name="file_agent")
        file_agent.output_artifact_ids.append(file_plan_artifact.artifact_id)
        file_agent.status = SubAgentStatus.completed
        file_agent.updated_at = datetime.now(timezone.utc)
        self._subagent_service.update_status(
            file_agent,
            file_agent.status,
            "plan",
            "file_plan_generated",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(file_agent.subagent_run_id)},
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.file_plan_generated,
            payload={"entries": tool_result.output.get("entries", [])},
        )

        needs_approval = True
        approval_requests = []
        approval_requests.append({"type": "file_operation", "target_path": target_paths[0]})
        file_agent.need_approval = True
        file_agent.status = SubAgentStatus.waiting_approval
        self._subagent_service.update_status(
            file_agent,
            file_agent.status,
            "approval",
            "awaiting_approval",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_waiting_approval,
            payload={"subagent_run_id": str(file_agent.subagent_run_id)},
        )
        return OrchestrationResult(
            artifacts=[plan_artifact, file_plan_artifact],
            need_user_input=False,
            need_approval=needs_approval,
            open_questions=[],
            approval_requests=approval_requests,
        )

    def _run_document_task(
        self,
        task: Task,
        run: Run,
        target_paths: list[str],
    ) -> OrchestrationResult:
        planner = self._create_subagent(task, run, "Planner", SubAgentRole.planner)
        plan_summary = self._llm_client.generate_text(get_prompt("planner"))
        plan_artifact = self._create_artifact(task, run, ArtifactType.todo_list, plan_summary)
        self._workflow_engine.create_checkpoint(run, node_name="planner")
        planner.output_artifact_ids.append(plan_artifact.artifact_id)
        self._subagent_service.update_status(
            planner,
            SubAgentStatus.completed,
            "plan",
            "planning_done",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(planner.subagent_run_id)},
        )

        researcher = self._create_subagent(task, run, "Research Agent", SubAgentRole.research)
        tool_result = self._execute_tool(
            task,
            run,
            researcher.subagent_run_id,
            ToolRequest(tool_type=ToolType.list_directory, payload={"path": target_paths[0]}),
        )
        summary = self._llm_client.generate_text(get_prompt("document_summarizer"))
        summary_artifact = self._create_artifact(task, run, ArtifactType.document_summary, summary)
        todo_artifact = self._create_artifact(task, run, ArtifactType.todo_list, summary)
        self._workflow_engine.create_checkpoint(run, node_name="research_agent")
        researcher.output_artifact_ids.extend(
            [summary_artifact.artifact_id, todo_artifact.artifact_id]
        )
        self._subagent_service.update_status(
            researcher,
            SubAgentStatus.completed,
            "summarize",
            "summary_done",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(researcher.subagent_run_id)},
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.local_summary_generated,
            payload={"entries": tool_result.output.get("entries", [])},
        )
        return OrchestrationResult(
            artifacts=[plan_artifact, summary_artifact, todo_artifact],
            need_user_input=False,
            need_approval=False,
            open_questions=[],
            approval_requests=[],
        )

    def _run_repo_task(self, task: Task, run: Run, repo_path: str) -> OrchestrationResult:
        planner = self._create_subagent(task, run, "Planner", SubAgentRole.planner)
        plan_summary = self._llm_client.generate_text(get_prompt("planner"))
        plan_artifact = self._create_artifact(task, run, ArtifactType.todo_list, plan_summary)
        self._workflow_engine.create_checkpoint(run, node_name="planner")
        planner.output_artifact_ids.append(plan_artifact.artifact_id)
        self._subagent_service.update_status(
            planner,
            SubAgentStatus.completed,
            "plan",
            "planning_done",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(planner.subagent_run_id)},
        )

        terminal = self._create_subagent(task, run, "Terminal Agent", SubAgentRole.terminal)
        tool_result = self._execute_tool(
            task,
            run,
            terminal.subagent_run_id,
            ToolRequest(
                tool_type=ToolType.run_tests,
                payload={"path": repo_path},
                requires_approval=True,
            ),
        )
        diagnosis = self._llm_client.generate_text(get_prompt("repo_diagnosis"))
        report_artifact = self._create_artifact(
            task,
            run,
            ArtifactType.repo_analysis_report,
            diagnosis,
        )
        test_artifact = self._create_artifact(
            task,
            run,
            ArtifactType.test_diagnosis_report,
            diagnosis,
        )
        self._workflow_engine.create_checkpoint(run, node_name="terminal_agent")
        terminal.output_artifact_ids.extend(
            [report_artifact.artifact_id, test_artifact.artifact_id]
        )
        terminal.status = SubAgentStatus.completed
        terminal.updated_at = datetime.now(timezone.utc)
        self._subagent_service.update_status(
            terminal,
            terminal.status,
            "diagnose",
            "diagnosis_done",
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_completed,
            payload={"subagent_run_id": str(terminal.subagent_run_id)},
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.command_requested,
            payload={"path": repo_path, "requires_approval": tool_result.requires_approval},
        )

        needs_approval = tool_result.requires_approval
        approval_requests = []
        if needs_approval:
            approval_requests.append({"type": "run_tests", "path": repo_path})
            terminal.need_approval = True
            terminal.status = SubAgentStatus.waiting_approval
            self._subagent_service.update_status(
                terminal,
                terminal.status,
                "approval",
                "awaiting_approval",
            )
            self._event_service.record_event(
                task_id=task.task_id,
                run_id=run.run_id,
                event_type=EventType.subagent_waiting_approval,
                payload={"subagent_run_id": str(terminal.subagent_run_id)},
            )
        return OrchestrationResult(
            artifacts=[plan_artifact, report_artifact, test_artifact],
            need_user_input=False,
            need_approval=needs_approval,
            open_questions=[],
            approval_requests=approval_requests,
        )

    def _create_subagent(
        self,
        task: Task,
        run: Run,
        agent_name: str,
        role: SubAgentRole,
    ):
        subagent = self._subagent_service.create_subagent(
            task.task_id,
            run.run_id,
            agent_name,
            role,
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.subagent_started,
            payload={"subagent_run_id": str(subagent.subagent_run_id)},
        )
        return subagent

    def _create_artifact(
        self,
        task: Task,
        run: Run,
        artifact_type: ArtifactType,
        summary: str,
    ) -> Artifact:
        artifact = Artifact(
            artifact_id=uuid4(),
            task_id=task.task_id,
            run_id=run.run_id,
            artifact_type=artifact_type,
            version=1,
            parent_artifact_id=None,
            summary=summary,
            content_ref=f"artifact:{task.task_id}:{artifact_type.value}",
            status="generated",
        )
        return self._workflow_engine.create_artifact(run, artifact)

    def _execute_tool(
        self,
        task: Task,
        run: Run,
        subagent_run_id: UUID,
        request: ToolRequest,
    ) -> ToolResult:
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=EventType.tool_call_started,
            payload={"subagent_run_id": str(subagent_run_id), "tool": request.tool_type.value},
        )
        result = self._tool_client.execute(request)
        event_type = (
            EventType.tool_call_completed
            if result.status in {"ok", "pending_approval", "stub"}
            else EventType.tool_call_failed
        )
        self._event_service.record_event(
            task_id=task.task_id,
            run_id=run.run_id,
            event_type=event_type,
            payload={
                "subagent_run_id": str(subagent_run_id),
                "tool": request.tool_type.value,
                "status": result.status,
            },
        )
        return result
