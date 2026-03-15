from typing import Protocol

from app.tools.models import ToolRequest, ToolResult


class ToolClient(Protocol):
    def execute(self, request: ToolRequest) -> ToolResult:
        ...
