from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.enums import RunStatus
from app.domain.models import Artifact, Checkpoint, Run, Task
from app.events.bus import InMemoryEventBus
from app.events.models import Event, EventType
from app.repositories.base import ArtifactRepository, CheckpointRepository, RunRepository
from app.workflows.interfaces import WorkflowEngine


class StubWorkflowEngine(WorkflowEngine):
    def __init__(
        self,
        run_repo: RunRepository,
        checkpoint_repo: CheckpointRepository,
        artifact_repo: ArtifactRepository,
        event_bus: InMemoryEventBus,
    ) -> None:
        self._run_repo = run_repo
        self._checkpoint_repo = checkpoint_repo
        self._artifact_repo = artifact_repo
        self._event_bus = event_bus

    def start_task(self, task: Task) -> Run:
        run = Run(
            run_id=uuid4(),
            task_id=task.task_id,
            thread_id=str(uuid4()),
            graph_version="v0",
            run_status=RunStatus.active,
            started_at=datetime.now(timezone.utc),
            ended_at=None,
            resume_from_checkpoint_id=None,
        )
        self._run_repo.create(run)
        self._event_bus.publish(
            Event(
                event_id=uuid4(),
                task_id=task.task_id,
                run_id=run.run_id,
                event_type=EventType.run_created,
                payload={"run_id": str(run.run_id)},
                created_at=datetime.now(timezone.utc),
            )
        )
        return run

    def create_checkpoint(self, run: Run, node_name: str) -> Checkpoint:
        checkpoint = Checkpoint(
            checkpoint_id=uuid4(),
            run_id=run.run_id,
            node_name=node_name,
            state_snapshot_ref=f"snapshot:{run.run_id}",
            artifact_refs=[],
            summary=f"Checkpoint at {node_name}",
            created_at=datetime.now(timezone.utc),
            rollbackable=True,
        )
        self._checkpoint_repo.create(checkpoint)
        self._event_bus.publish(
            Event(
                event_id=uuid4(),
                task_id=run.task_id,
                run_id=run.run_id,
                event_type=EventType.node_completed,
                payload={"checkpoint_id": str(checkpoint.checkpoint_id), "node_name": node_name},
                created_at=datetime.now(timezone.utc),
            )
        )
        return checkpoint

    def create_artifact(self, run: Run, artifact: Artifact) -> Artifact:
        created = self._artifact_repo.create(artifact)
        self._event_bus.publish(
            Event(
                event_id=uuid4(),
                task_id=run.task_id,
                run_id=run.run_id,
                event_type=EventType.artifact_generated,
                payload={"artifact_id": str(created.artifact_id)},
                created_at=datetime.now(timezone.utc),
            )
        )
        return created

    def request_rollback(self, checkpoint_id: UUID, reason: str) -> Checkpoint:
        checkpoint = self._checkpoint_repo.get(checkpoint_id)
        run = self._run_repo.get(checkpoint.run_id)
        self._event_bus.publish(
            Event(
                event_id=uuid4(),
                task_id=run.task_id,
                run_id=checkpoint.run_id,
                event_type=EventType.rollback_requested,
                payload={"checkpoint_id": str(checkpoint_id), "reason": reason},
                created_at=datetime.now(timezone.utc),
            )
        )
        return checkpoint
