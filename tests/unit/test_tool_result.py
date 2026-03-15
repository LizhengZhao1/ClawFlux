from app.domain.enums import ToolType
from app.tools.fake import FakeToolClient
from app.tools.models import ToolRequest


def test_tool_result_schema() -> None:
    client = FakeToolClient()
    request = ToolRequest(tool_type=ToolType.list_directory, payload={"path": "."})
    result = client.execute(request)
    assert result.tool_type == ToolType.list_directory
    assert result.status == "ok"
