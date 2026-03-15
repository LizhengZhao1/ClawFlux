from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Optional
from uuid import UUID


class EventType(str, Enum):
    task_created = "task_created"
    run_created = "run_created"
    stage_changed = "stage_changed"
    node_started = "node_started"
    node_completed = "node_completed"
    artifact_generated = "artifact_generated"
    waiting_for_input = "waiting_for_input"
    waiting_for_approval = "waiting_for_approval"
    rollback_requested = "rollback_requested"
    rollback_completed = "rollback_completed"
    task_completed = "task_completed"
    task_failed = "task_failed"
    subagent_assigned = "subagent_assigned"
    subagent_started = "subagent_started"
    subagent_progress_updated = "subagent_progress_updated"
    subagent_waiting_input = "subagent_waiting_input"
    subagent_waiting_approval = "subagent_waiting_approval"
    subagent_completed = "subagent_completed"
    subagent_failed = "subagent_failed"
    tool_call_started = "tool_call_started"
    tool_call_completed = "tool_call_completed"
    tool_call_failed = "tool_call_failed"
    file_plan_generated = "file_plan_generated"
    command_requested = "command_requested"
    command_completed = "command_completed"
    local_summary_generated = "local_summary_generated"


@dataclass
class Event:
    event_id: UUID
    task_id: UUID
    run_id: Optional[UUID]
    event_type: EventType
    payload: dict[str, Any]
    created_at: datetime
