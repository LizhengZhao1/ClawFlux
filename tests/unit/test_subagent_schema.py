from datetime import datetime, timezone
from uuid import uuid4

from app.domain.enums import SubAgentRole, SubAgentStatus
from app.schemas.subagent import SubAgentRunResponse


def test_subagent_run_schema() -> None:
    data = SubAgentRunResponse(
        subagent_run_id=uuid4(),
        parent_task_id=uuid4(),
        parent_run_id=uuid4(),
        agent_name="Planner",
        agent_role=SubAgentRole.planner,
        status=SubAgentStatus.running,
        current_step="step",
        current_action="action",
        assigned_input=None,
        output_artifact_ids=[],
        need_user_input=False,
        need_approval=False,
        error_message=None,
        started_at=datetime.now(timezone.utc),
        updated_at=datetime.now(timezone.utc),
    )
    assert data.agent_role == SubAgentRole.planner
