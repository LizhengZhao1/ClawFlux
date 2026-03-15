from enum import Enum


class TaskStatus(str, Enum):
    draft = "Draft"
    queued = "Queued"
    running = "Running"
    waiting_for_input = "WaitingForInput"
    waiting_for_approval = "WaitingForApproval"
    paused = "Paused"
    failed = "Failed"
    rolled_back = "RolledBack"
    completed = "Completed"
    accepted = "Accepted"
    archived = "Archived"


class RunStatus(str, Enum):
    pending = "Pending"
    active = "Active"
    paused = "Paused"
    failed = "Failed"
    completed = "Completed"


class Stage(str, Enum):
    planning = "Planning"
    analyzing = "Analyzing"
    dispatching = "Dispatching"
    executing = "Executing"
    generating = "Generating"
    testing = "Testing"
    reviewing = "Reviewing"
    finalizing = "Finalizing"
    publishing = "Publishing"


class RiskLevel(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"


class ArtifactType(str, Enum):
    code = "Code"
    checklist = "Checklist"
    docs = "Docs"
    test = "Test"
    logs = "Logs"
    pr = "PR"
    file_operation_plan = "FileOperationPlan"
    file_operation_report = "FileOperationReport"
    document_summary = "DocumentSummary"
    todo_list = "TodoList"
    repo_analysis_report = "RepoAnalysisReport"
    test_diagnosis_report = "TestDiagnosisReport"
    command_execution_report = "CommandExecutionReport"


class ActionType(str, Enum):
    pause = "pause"
    resume = "resume"
    stop = "stop"
    rollback = "rollback"
    retry = "retry"
    fork = "fork"
    approve = "approve"
    reject = "reject"
    provide_input = "provide_input"


class TaskType(str, Enum):
    file_organization = "file_organization"
    document_summary = "document_summary"
    repo_diagnosis = "repo_diagnosis"


class SubAgentStatus(str, Enum):
    pending = "Pending"
    running = "Running"
    waiting_input = "WaitingInput"
    waiting_approval = "WaitingApproval"
    blocked = "Blocked"
    failed = "Failed"
    completed = "Completed"
    cancelled = "Cancelled"


class SubAgentRole(str, Enum):
    planner = "Planner"
    file_agent = "FileAgent"
    research = "ResearchAgent"
    terminal = "TerminalAgent"
    coding = "CodingAgent"
    verifier = "VerifierAgent"


class ToolType(str, Enum):
    list_directory = "list_directory"
    read_file = "read_file"
    write_file = "write_file"
    rename_file = "rename_file"
    move_file = "move_file"
    search_text = "search_text"
    run_command = "run_command"
    get_command_status = "get_command_status"
    stop_command = "stop_command"
    parse_markdown = "parse_markdown"
    parse_text = "parse_text"
    parse_pdf = "parse_pdf"
    read_repo = "read_repo"
    search_code = "search_code"
    run_tests = "run_tests"
    inspect_logs = "inspect_logs"
