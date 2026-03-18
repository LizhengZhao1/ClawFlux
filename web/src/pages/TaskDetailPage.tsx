import { useCallback, useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'

import type { ActionType, TaskDetailResponse } from '../api/types'
import { rollbackCheckpoint } from '../api/checkpoints'
import { getApprovalRequests, getOpenQuestions, submitApproval, submitUserInput } from '../api/hitl'
import { createTaskAction, getTaskDetail } from '../api/tasks'
import { Section } from '../components/Section'
import { Button } from '../components/ui/Button'
import { TaskArtifactsPanel } from '../components/task-detail/TaskArtifactsPanel'
import { TaskControlPanel } from '../components/task-detail/TaskControlPanel'
import { TaskHeader } from '../components/task-detail/TaskHeader'
import { TaskHitlPanel } from '../components/task-detail/TaskHitlPanel'
import { TaskSubagentsPanel } from '../components/task-detail/TaskSubagentsPanel'
import { TaskTimeline } from '../components/task-detail/TaskTimeline'

type ApprovalItem = { request: unknown; decision: 'approve' | 'reject' }

export function TaskDetailPage() {
  const params = useParams()
  const taskId = params.taskId || ''
  const [detail, setDetail] = useState<TaskDetailResponse | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [actor, setActor] = useState('web')

  const [openQuestions, setOpenQuestions] = useState<string[]>([])
  const [approvalItems, setApprovalItems] = useState<ApprovalItem[]>([])

  const refresh = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const data = await getTaskDetail(taskId)
      setDetail(data)

      if (data.needs_user_input) {
        const qs = await getOpenQuestions(taskId)
        setOpenQuestions(qs)
      } else {
        setOpenQuestions([])
      }

      if (data.needs_approval) {
        const reqs = (await getApprovalRequests(taskId)) as unknown[]
        setApprovalItems(reqs.map((r: unknown) => ({ request: r, decision: 'approve' })))
      } else {
        setApprovalItems([])
      }
    } catch (e) {
      setError(e instanceof Error ? e.message : '加载任务详情失败')
    } finally {
      setLoading(false)
    }
  }, [taskId])

  useEffect(() => {
    if (!taskId) return
    refresh().catch(() => undefined)
  }, [refresh, taskId])

  async function act(actionType: ActionType, payload: object = {}) {
    await createTaskAction(taskId, actionType, payload, actor)
    await refresh()
  }

  async function onSubmitInput(answers: Record<string, string>) {
    const inputs = openQuestions.map((q) => ({ question: q, answer: answers[q] || '' }))
    await submitUserInput(taskId, inputs, actor)
    await refresh()
  }

  async function onSubmitApproval() {
    const approvals = approvalItems.map((item) => ({ request: item.request, decision: item.decision }))
    await submitApproval(taskId, approvals, actor)
    await refresh()
  }

  async function onRollback(checkpointId: string, reason: string) {
    await rollbackCheckpoint(checkpointId, reason, actor)
    await refresh()
  }

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <div className="text-lg font-semibold text-zinc-50">Task Detail</div>
          <div className="mt-1 text-sm text-zinc-400">{taskId}</div>
        </div>
        <div className="flex items-center gap-2">
          <div className="text-xs text-zinc-400">actor</div>
          <input
            value={actor}
            onChange={(e) => setActor(e.target.value)}
            className="h-8 w-28 rounded-lg border border-zinc-800 bg-zinc-900/40 px-2 text-xs text-zinc-100"
          />
          <Button size="sm" variant="ghost" onClick={() => refresh().catch(() => undefined)}>
            Refresh
          </Button>
        </div>
      </div>

      {error ? (
        <div className="rounded-xl border border-red-500/20 bg-red-500/10 p-3 text-sm text-red-100">{error}</div>
      ) : null}
      {loading && !detail ? <div className="text-sm text-zinc-400">加载中…</div> : null}

      {detail ? (
        <>
          <TaskHeader task={detail} />
          <div className="grid gap-4 lg:grid-cols-3">
            <div className="flex flex-col gap-4 lg:col-span-2">
              <TaskTimeline timeline={detail.timeline} />
              <TaskSubagentsPanel subagents={detail.subagents} />
            </div>
            <div className="flex flex-col gap-4">
              <TaskArtifactsPanel artifacts={detail.artifacts} />
              <TaskHitlPanel
                needsUserInput={detail.needs_user_input}
                openQuestions={openQuestions}
                onSubmitInput={(answers) => onSubmitInput(answers).catch(() => undefined)}
                needsApproval={detail.needs_approval}
                approvalItems={approvalItems}
                onUpdateApproval={(idx, decision) =>
                  setApprovalItems((prev) => prev.map((p, i) => (i === idx ? { ...p, decision } : p)))
                }
                onSubmitApproval={() => onSubmitApproval().catch(() => undefined)}
              />
              <TaskControlPanel
                rollbackPoints={detail.rollback_points}
                onPause={() => act('pause').catch(() => undefined)}
                onResume={() => act('resume').catch(() => undefined)}
                onRetry={() => act('retry').catch(() => undefined)}
                onStop={() => act('stop').catch(() => undefined)}
                onRollback={(checkpointId, reason) => onRollback(checkpointId, reason).catch(() => undefined)}
              />
              <Section title="说明">
                <div className="text-sm text-zinc-400">
                  当前 HITL/Approval 提交会清空 runtime 中的 open_questions/approval_requests 并将任务状态切回 Running。
                </div>
              </Section>
            </div>
          </div>
        </>
      ) : null}
    </div>
  )
}
