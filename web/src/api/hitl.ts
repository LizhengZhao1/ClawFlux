import { api } from './client'

export async function getOpenQuestions(taskId: string) {
  const res = await api.get<string[]>(`/hitl/${taskId}/open-questions`)
  return res.data
}

export async function getApprovalRequests(taskId: string) {
  const res = await api.get<object[]>(`/hitl/${taskId}/approval-requests`)
  return res.data
}

export async function submitUserInput(taskId: string, inputs: object[], actor: string) {
  const res = await api.post<{ status: 'ok' }>(`/hitl/${taskId}/submit-input`, { inputs, actor })
  return res.data
}

export async function submitApproval(taskId: string, approvals: object[], actor: string) {
  const res = await api.post<{ status: 'ok' }>(`/hitl/${taskId}/submit-approval`, {
    approvals,
    actor,
  })
  return res.data
}

