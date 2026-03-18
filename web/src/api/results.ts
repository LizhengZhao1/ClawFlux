import { api } from './client'
import type { ActionResponse, ArtifactResponse } from './types'

export async function listResults(taskId: string) {
  const res = await api.get<ArtifactResponse[]>('/results', { params: { task_id: taskId } })
  return res.data
}

export async function getResult(artifactId: string) {
  const res = await api.get<ArtifactResponse>(`/results/${artifactId}`)
  return res.data
}

export async function listResultVersions(artifactId: string) {
  const res = await api.get<ArtifactResponse[]>(`/results/${artifactId}/versions`)
  return res.data
}

export async function rollbackResult(artifactId: string, reason: string, actor: string) {
  const res = await api.post<ActionResponse>(`/results/${artifactId}/rollback`, { reason, actor })
  return res.data
}

