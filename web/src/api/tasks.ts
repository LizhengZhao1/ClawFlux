import { api } from './client'
import type {
  ActionResponse,
  ActionType,
  TaskDetailResponse,
  TaskResponse,
  TaskSummaryResponse,
  TaskType,
} from './types'

export async function listTasks(status?: string) {
  const res = await api.get<TaskSummaryResponse[]>('/tasks', { params: status ? { status } : {} })
  return res.data
}

export async function getTask(taskId: string) {
  const res = await api.get<TaskResponse>(`/tasks/${taskId}`)
  return res.data
}

export async function getTaskDetail(taskId: string) {
  const res = await api.get<TaskDetailResponse>(`/tasks/${taskId}/detail`)
  return res.data
}

export async function createTask(payload: { title: string; goal: string; type: string }) {
  const res = await api.post<TaskResponse>('/tasks', payload)
  return res.data
}

export async function createLocalTask(
  type: TaskType,
  payload: { title: string; goal: string; target_path?: string; repo_path?: string }
) {
  if (type === 'file_organization') {
    const res = await api.post<TaskResponse>('/tasks/local/file-organization', {
      title: payload.title,
      goal: payload.goal,
      target_path: payload.target_path,
    })
    return res.data
  }
  if (type === 'document_summary') {
    const res = await api.post<TaskResponse>('/tasks/local/document-summary', {
      title: payload.title,
      goal: payload.goal,
      target_path: payload.target_path,
    })
    return res.data
  }
  const res = await api.post<TaskResponse>('/tasks/local/repo-diagnosis', {
    title: payload.title,
    goal: payload.goal,
    repo_path: payload.repo_path,
  })
  return res.data
}

export async function createTaskAction(taskId: string, actionType: ActionType, payload: object, actor: string) {
  const res = await api.post<ActionResponse>(`/tasks/${taskId}/actions`, {
    action_type: actionType,
    payload,
    actor,
  })
  return res.data
}

