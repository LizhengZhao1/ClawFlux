# API Contracts

## Health

- GET /health
  - Response: {"status": "ok"}

## Tasks

- POST /tasks
  - Request: { "title": string, "goal": string, "type": string }
  - Response: TaskResponse

- POST /tasks/local/file-organization
  - Request: { "title": string, "goal": string, "target_path": string }
  - Response: TaskResponse

- POST /tasks/local/document-summary
  - Request: { "title": string, "goal": string, "target_path": string }
  - Response: TaskResponse

- POST /tasks/local/repo-diagnosis
  - Request: { "title": string, "goal": string, "repo_path": string }
  - Response: TaskResponse

- GET /tasks
  - Query: status=TaskStatus
  - Response: TaskSummaryResponse[]

- GET /tasks/{task_id}
  - Response: TaskResponse

- GET /tasks/{task_id}/detail
  - Response: TaskDetailResponse

- GET /tasks/{task_id}/events
  - Response: EventResponse[]

- GET /tasks/{task_id}/rollback-points
  - Query: run_id=UUID
  - Response: RollbackPointResponse[]

- POST /tasks/{task_id}/actions
  - Request: { "action_type": ActionType, "payload": object, "actor": string }
  - Response: ActionResponse

## Subagents

- GET /subagents?task_id={uuid}&run_id={uuid}
  - Response: SubAgentSummaryResponse[]

- GET /subagents/{subagent_run_id}
  - Response: SubAgentRunResponse

## HITL

- GET /hitl/{task_id}/open-questions
  - Response: string[]

- GET /hitl/{task_id}/approval-requests
  - Response: object[]

- POST /hitl/{task_id}/submit-input
  - Request: { "inputs": object[], "actor": string }
  - Response: { "status": "ok" }

- POST /hitl/{task_id}/submit-approval
  - Request: { "approvals": object[], "actor": string }
  - Response: { "status": "ok" }

## Results

- GET /results?task_id={uuid}
  - Response: ArtifactResponse[]

- GET /results/{artifact_id}
  - Response: ArtifactResponse

- GET /results/{artifact_id}/versions
  - Response: ArtifactResponse[]

- POST /results/{artifact_id}/rollback
  - Request: { "reason": string, "actor": string }
  - Response: ActionResponse

## Checkpoints

- POST /checkpoints/{checkpoint_id}/rollback
  - Request: { "reason": string, "actor": string }
  - Response: CheckpointResponse

## Schemas

TaskResponse:
- task_id
- title
- goal
- type
- status
- current_stage
- current_node
- progress
- risk_level
- created_at
- updated_at

CheckpointResponse:
- checkpoint_id
- run_id
- node_name
- state_snapshot_ref
- artifact_refs
- summary
- created_at
- rollbackable

RollbackPointResponse:
- checkpoint_id
- node_name
- created_at
- summary
- rollbackable

TaskSummaryResponse:
- task_id
- title
- type
- status
- current_stage
- current_node
- progress
- risk_level
- updated_at
- needs_user_input
- needs_approval
- has_rollback_points
- active_subagent_count

TaskDetailResponse:
- task_id
- title
- goal
- type
- status
- current_stage
- current_node
- progress
- risk_level
- created_at
- updated_at
- current_run
- timeline
- rollback_points
- artifacts
- subagents
- needs_user_input
- needs_approval

EventResponse:
- event_id
- task_id
- run_id
- event_type
- payload
- created_at

ActionResponse:
- action_id
- task_id
- run_id
- actor
- action_type
- payload
- created_at

SubAgentSummaryResponse:
- subagent_run_id
- agent_name
- agent_role
- status
- current_action
- assigned_input
- output_artifact_count
- need_user_input
- need_approval
- error_message
- updated_at

SubAgentRunResponse:
- subagent_run_id
- parent_task_id
- parent_run_id
- agent_name
- agent_role
- status
- current_step
- current_action
- assigned_input
- output_artifact_ids
- need_user_input
- need_approval
- error_message
- started_at
- updated_at

ArtifactResponse:
- artifact_id
- task_id
- run_id
- artifact_type
- version
- parent_artifact_id
- summary
- content_ref
- status
