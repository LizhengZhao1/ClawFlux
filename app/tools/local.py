from pathlib import Path

from app.domain.enums import ToolType
from app.tools.base import ToolClient
from app.tools.models import ToolRequest, ToolResult


class LocalToolClient(ToolClient):
    def execute(self, request: ToolRequest) -> ToolResult:
        tool_type = request.tool_type
        payload = request.payload
        if tool_type == ToolType.list_directory:
            path = Path(payload.get("path", "."))
            entries = [entry.name for entry in path.iterdir()]
            return ToolResult(tool_type, "ok", {"entries": entries}, None, False)
        if tool_type == ToolType.read_file:
            path = Path(payload["path"])
            return ToolResult(
                tool_type,
                "ok",
                {"content": path.read_text(encoding="utf-8")},
                None,
                False,
            )
        if tool_type == ToolType.search_text:
            path = Path(payload["path"])
            keyword = payload["keyword"]
            matches: list[str] = []
            for line in path.read_text(encoding="utf-8").splitlines():
                if keyword in line:
                    matches.append(line)
            return ToolResult(tool_type, "ok", {"matches": matches}, None, False)
        if tool_type in {
            ToolType.write_file,
            ToolType.rename_file,
            ToolType.move_file,
            ToolType.run_command,
            ToolType.stop_command,
            ToolType.get_command_status,
            ToolType.run_tests,
        }:
            return ToolResult(
                tool_type,
                "pending_approval",
                {"payload": payload},
                None,
                True,
            )
        if tool_type in {ToolType.parse_markdown, ToolType.parse_text}:
            text = payload.get("text", "")
            lines = text.splitlines()
            return ToolResult(tool_type, "ok", {"lines": lines}, None, False)
        if tool_type == ToolType.parse_pdf:
            return ToolResult(
                tool_type,
                "stub",
                {"message": "pdf parsing not implemented"},
                None,
                False,
            )
        if tool_type in {ToolType.read_repo, ToolType.search_code, ToolType.inspect_logs}:
            return ToolResult(tool_type, "stub", {"payload": payload}, None, False)
        return ToolResult(tool_type, "unsupported", {"payload": payload}, "Unsupported tool", False)
