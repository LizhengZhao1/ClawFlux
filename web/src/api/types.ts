export type UUID = string

export type TaskStatus =
  | 'Draft'
  | 'Queued'
  | 'Running'
  | 'WaitingForInput'
  | 'WaitingForApproval'
  | 'Paused'
  | 'Failed'
  | 'RolledBack'
  | 'Completed'
  | 'Accepted'
  | 'Archived'

export type Stage =
  | 'Planning'
  | 'Analyzing'
  | 'Dispatching'
  | 'Executing'
  | 'Generating'
  | 'Testing'
  | 'Reviewing'
  | 'Finalizing'
  | 'Publishing'

export type RiskLevel = 'Low' | 'Medium' | 'High'

export type TaskType = 'file_organization' | 'document_summary' | 'repo_diagnosis'

export type ActionType =
  | 'pause'
  | 'resume'
  | 'stop'
  | 'rollback'
  | 'retry'
  | 'fork'
  | 'approve'
  | 'reject'
  | 'provide_input'

export type SubAgentStatus =
  | 'Pending'
  | 'Running'
  | 'WaitingInput'
  | 'WaitingApproval'
  | 'Blocked'
  | 'Failed'
  | 'Completed'
  | 'Cancelled'

export type SubAgentRole =
  | 'Planner'
  | 'FileAgent'
  | 'ResearchAgent'
  | 'TerminalAgent'
  | 'CodingAgent'
  | 'VerifierAgent'

export type TaskResponse = {
  task_id: UUID
  title: string
  goal: string
  type: string
  status: TaskStatus
  current_stage: Stage
  current_node: string
  progress: number
  risk_level: RiskLevel
  created_at: string
  updated_at: string
}

export type TaskSummaryResponse = {
  task_id: UUID
  title: string
  type: string
  status: TaskStatus
  current_stage: Stage
  current_node: string
  progress: number
  risk_level: RiskLevel
  updated_at: string
  needs_user_input: boolean
  needs_approval: boolean
  has_rollback_points: boolean
  active_subagent_count?: number
}

export type EventResponse = {
  event_id: UUID
  task_id: UUID
  run_id: UUID | null
  event_type: string
  payload: unknown
  created_at: string
}

export type RollbackPointResponse = {
  checkpoint_id: UUID
  node_name: string
  created_at: string
  summary: string
  rollbackable: boolean
}

export type ArtifactSummaryResponse = {
  artifact_id: UUID
  artifact_type: string
  version: number
  summary: string
  status: string
}

export type SubAgentSummaryResponse = {
  subagent_run_id: UUID
  agent_name: string
  agent_role: SubAgentRole
  status: SubAgentStatus
  current_action: string
  assigned_input: string
  output_artifact_count: number
  need_user_input: boolean
  need_approval: boolean
  error_message: string
  updated_at: string
}

export type TaskDetailResponse = {
  task_id: UUID
  title: string
  goal: string
  type: string
  status: TaskStatus
  current_stage: Stage
  current_node: string
  progress: number
  risk_level: RiskLevel
  created_at: string
  updated_at: string
  current_run: {
    run_id: UUID
    run_status: string
    started_at: string
    ended_at: string | null
  } | null
  timeline: EventResponse[]
  rollback_points: RollbackPointResponse[]
  artifacts: ArtifactSummaryResponse[]
  subagents: SubAgentSummaryResponse[]
  needs_user_input: boolean
  needs_approval: boolean
}

export type SubAgentRunResponse = {
  subagent_run_id: UUID
  parent_task_id: UUID
  parent_run_id: UUID
  agent_name: string
  agent_role: SubAgentRole
  status: SubAgentStatus
  current_step: string
  current_action: string
  assigned_input: string
  output_artifact_ids: UUID[]
  need_user_input: boolean
  need_approval: boolean
  error_message: string
  started_at: string
  updated_at: string
}

export type ArtifactResponse = {
  artifact_id: UUID
  task_id: UUID
  run_id: UUID
  artifact_type: string
  version: number
  parent_artifact_id: UUID | null
  summary: string
  content_ref: string
  status: string
}

export type ActionResponse = {
  action_id: UUID
  task_id: UUID
  run_id: UUID | null
  actor: string
  action_type: ActionType
  payload: unknown
  created_at: string
}

export type HealthResponse = { status: 'ok' }

