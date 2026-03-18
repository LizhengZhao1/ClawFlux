import { useEffect, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'

import type { SubAgentSummaryResponse, TaskSummaryResponse } from '../api/types'
import { listSubagents } from '../api/subagents'
import { listTasks } from '../api/tasks'
import { Section } from '../components/Section'
import { StatusPill } from '../components/StatusPill'
import { Button } from '../components/ui/Button'
import { formatDateTime } from '../utils/format'

export function AgentsPage() {
  const [params, setParams] = useSearchParams()
  const taskId = params.get('task_id') || ''
  const [tasks, setTasks] = useState<TaskSummaryResponse[]>([])
  const [list, setList] = useState<SubAgentSummaryResponse[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    listTasks()
      .then((t) => setTasks(t))
      .catch(() => undefined)
  }, [])

  useEffect(() => {
    if (!taskId) return
    listSubagents({ task_id: taskId })
      .then((data) => setList(data))
      .catch((e) => setError(e instanceof Error ? e.message : '加载 subagent 失败'))
      .finally(() => setLoading(false))
  }, [taskId])

  return (
    <div className="flex flex-col gap-4">
      <div>
        <div className="text-lg font-semibold text-zinc-50">Agent Panel</div>
        <div className="mt-1 text-sm text-zinc-400">按任务查看所有 subagent 的实时状态分布。</div>
      </div>

      <Section
        title="选择任务"
        right={
          <Button
            size="sm"
            variant="ghost"
            onClick={() => (taskId ? setParams({ task_id: taskId }) : setParams({}))}
          >
            Refresh
          </Button>
        }
      >
        <select
          value={taskId}
          onChange={(e) => {
            const next = e.target.value
            setError(null)
            setList([])
            setLoading(Boolean(next))
            setParams(next ? { task_id: next } : {})
          }}
          className="h-10 w-full rounded-xl border border-zinc-800 bg-zinc-900/40 px-3 text-sm text-zinc-100"
        >
          <option value="">请选择一个 task</option>
          {tasks.map((t) => (
            <option key={t.task_id} value={t.task_id}>
              {t.title} ({t.status})
            </option>
          ))}
        </select>
      </Section>

      <Section title="Subagents">
        {error ? <div className="text-sm text-red-200">{error}</div> : null}
        {!taskId ? <div className="text-sm text-zinc-400">先选择一个 task 才能查看 subagent 列表。</div> : null}
        {loading ? <div className="text-sm text-zinc-400">加载中…</div> : null}
        {taskId && !loading && list.length === 0 ? <div className="text-sm text-zinc-400">暂无 subagent</div> : null}
        <div className="grid gap-2">
          {list.map((s) => (
            <Link
              key={s.subagent_run_id}
              to={`/agents/${s.subagent_run_id}`}
              className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2 hover:bg-zinc-800/30"
            >
              <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="flex flex-wrap items-center gap-2">
                    <div className="truncate text-sm font-medium text-zinc-100">{s.agent_name}</div>
                    <StatusPill label={s.status} />
                  </div>
                  <div className="mt-1 text-xs text-zinc-500">
                    {s.agent_role} · {s.current_action || '-'} · artifacts {s.output_artifact_count}
                  </div>
                  {s.error_message ? <div className="mt-1 text-xs text-red-200">{s.error_message}</div> : null}
                </div>
                <div className="shrink-0 text-right text-xs text-zinc-500">{formatDateTime(s.updated_at)}</div>
              </div>
            </Link>
          ))}
        </div>
      </Section>
    </div>
  )
}
