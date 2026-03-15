from dataclasses import dataclass
from typing import Any

from app.domain.enums import ToolType


@dataclass
class ToolRequest:
    tool_type: ToolType
    payload: dict[str, Any]
    requires_approval: bool = False


@dataclass
class ToolResult:
    tool_type: ToolType
    status: str
    output: dict[str, Any]
    error: str | None
    requires_approval: bool
