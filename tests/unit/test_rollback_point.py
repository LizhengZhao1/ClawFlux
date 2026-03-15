from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.checkpoint import RollbackPointResponse


def test_rollback_point_serialization() -> None:
    point = RollbackPointResponse(
        checkpoint_id=uuid4(),
        node_name="planner",
        created_at=datetime.now(timezone.utc),
        summary="Checkpoint",
        rollbackable=True,
    )
    assert point.rollbackable is True
