from typing import Protocol
from uuid import UUID

from app.domain.models import Artifact, Checkpoint, Run, Task


class WorkflowEngine(Protocol):
    def start_task(self, task: Task) -> Run:
        ...

    def create_checkpoint(self, run: Run, node_name: str) -> Checkpoint:
        ...

    def create_artifact(self, run: Run, artifact: Artifact) -> Artifact:
        ...

    def request_rollback(self, checkpoint_id: UUID, reason: str) -> Checkpoint:
        ...
