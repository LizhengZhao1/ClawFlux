import { useCallback, useEffect, useMemo, useState } from 'react'

import type { ActionType, TaskStatus, TaskSummaryResponse } from '../api/types'
import { createTaskAction, listTasks } from '../api/tasks'
import { Section } from '../components/Section'
import { TaskCard } from '../components/TaskCard'
import { Button } from '../components/ui/Button'

const statuses: { label: string; value: TaskStatus }[] = [
  { label: 'Running', value: 'Running' },
  { label: 'WaitingForInput', value: 'WaitingForInput' },
  { label: 'WaitingForApproval', value: 'WaitingForApproval' },
  { label: 'Paused', value: 'Paused' },
  { label: 'Failed', value: 'Failed' },
  { label: 'Completed', value: 'Completed' },
  { label: 'Accepted', value: 'Accepted' },
]

export function TaskBoardPage() {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [tasks, setTasks] = useState<TaskSummaryResponse[]>([])
  const [filter, setFilter] = useState<TaskStatus | 'All'>('All')
  const [actor, setActor] = useState('web')

  const refresh = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const data = await listTasks(filter === 'All' ? undefined : filter)
      setTasks(data)
    } catch (e) {
      setError(e instanceof Error ? e.message : '加载任务失败')
    } finally {
      setLoading(false)
    }
  }, [filter])

  useEffect(() => {
    refresh().catch(() => undefined)
  }, [refresh])

  async function act(taskId: string, actionType: ActionType) {
    await createTaskAction(taskId, actionType, {}, actor)
    await refresh()
  }

  const grouped = useMemo(() => {
    const map = new Map<string, TaskSummaryResponse[]>()
    for (const t of tasks) {
      const key = t.status
      map.set(key, [...(map.get(key) || []), t])
    }
    return map
  }, [tasks])

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <div className="text-lg font-semibold text-zinc-50">Task Board</div>
          <div className="mt-1 text-sm text-zinc-400">快速知道哪些任务在跑、卡在哪里、哪里需要你介入。</div>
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

      <Section
        title="筛选"
        right={
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value as TaskStatus | 'All')}
            className="h-9 rounded-xl border border-zinc-800 bg-zinc-900/40 px-3 text-sm text-zinc-100"
          >
            <option value="All">All</option>
            {statuses.map((s) => (
              <option key={s.value} value={s.value}>
                {s.label}
              </option>
            ))}
          </select>
        }
      >
        {error ? <div className="text-sm text-red-200">{error}</div> : null}
        {loading ? <div className="text-sm text-zinc-400">加载中…</div> : null}
        {!loading && tasks.length === 0 ? <div className="text-sm text-zinc-400">暂无任务</div> : null}
      </Section>

      {filter === 'All'
        ? statuses.map((s) => {
            const list = grouped.get(s.value) || []
            return (
              <Section key={s.value} title={`${s.label} (${list.length})`}>
                {list.length === 0 ? (
                  <div className="text-sm text-zinc-500">无</div>
                ) : (
                  <div className="grid gap-3">
                    {list.map((t) => (
                      <TaskCard
                        key={t.task_id}
                        task={t}
                        onPause={(id) => act(id, 'pause')}
                        onResume={(id) => act(id, 'resume')}
                        onRetry={(id) => act(id, 'retry')}
                      />
                    ))}
                  </div>
                )}
              </Section>
            )
          })
        : (
            <Section title={`Tasks (${tasks.length})`}>
              <div className="grid gap-3">
                {tasks.map((t) => (
                  <TaskCard
                    key={t.task_id}
                    task={t}
                    onPause={(id) => act(id, 'pause')}
                    onResume={(id) => act(id, 'resume')}
                    onRetry={(id) => act(id, 'retry')}
                  />
                ))}
              </div>
            </Section>
          )}
      <Section title="注意">
        <div className="text-sm text-zinc-400">
          Retry/Stop/Fork 等动作当前后端仅记录 action 或部分更新状态，编排重跑属于后续迭代。
        </div>
      </Section>
    </div>
  )
}
