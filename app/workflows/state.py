import operator
from typing import Annotated, Any, TypedDict
from uuid import UUID

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

from app.domain.models import Artifact, Run, Task


class AgentState(TypedDict):
    task: Task
    run: Run
    target_paths: list[str]
    artifacts: Annotated[list[Artifact], operator.add]
    subagent_ids: Annotated[list[UUID], operator.add]
    messages: Annotated[list[BaseMessage], add_messages]
    
    # Context data
    tool_outputs: dict[str, Any]
    approval_requests: Annotated[list[dict], operator.add]
    need_user_input: bool
    need_approval: bool
