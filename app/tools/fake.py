from app.tools.base import ToolClient
from app.tools.models import ToolRequest, ToolResult


class FakeToolClient(ToolClient):
    def execute(self, request: ToolRequest) -> ToolResult:
        return ToolResult(
            tool_type=request.tool_type,
            status="ok",
            output={"payload": request.payload, "fake": True},
            error=None,
            requires_approval=request.requires_approval,
        )
