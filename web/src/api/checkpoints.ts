import { api } from './client'

export async function rollbackCheckpoint(checkpointId: string, reason: string, actor: string) {
  const res = await api.post(`/checkpoints/${checkpointId}/rollback`, { reason, actor })
  return res.data
}

