import { api } from './client'
import type { HealthResponse } from './types'

export async function getHealth() {
  const res = await api.get<HealthResponse>('/health')
  return res.data
}

