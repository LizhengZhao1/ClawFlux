import { api } from './client'
import type { SubAgentRunResponse, SubAgentSummaryResponse } from './types'

export async function listSubagents(params: { task_id?: string; run_id?: string }) {
  const res = await api.get<SubAgentSummaryResponse[]>('/subagents', { params })
  return res.data
}

export async function getSubagent(subagentRunId: string) {
  const res = await api.get<SubAgentRunResponse>(`/subagents/${subagentRunId}`)
  return res.data
}

