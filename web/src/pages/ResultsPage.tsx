import { useEffect, useState } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router-dom'

import type { ArtifactResponse, TaskSummaryResponse } from '../api/types'
import { listResults } from '../api/results'
import { listTasks } from '../api/tasks'
import { Section } from '../components/Section'
import { Button } from '../components/ui/Button'

export function ResultsPage() {
  const navigate = useNavigate()
  const [params, setParams] = useSearchParams()
  const taskId = params.get('task_id') || ''
  const [tasks, setTasks] = useState<TaskSummaryResponse[]>([])
  const [list, setList] = useState<ArtifactResponse[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    listTasks()
      .then((t) => setTasks(t))
      .catch(() => undefined)
  }, [])

  useEffect(() => {
    if (!taskId) return
    listResults(taskId)
      .then((data) => setList(data))
      .catch((e) => setError(e instanceof Error ? e.message : '加载 artifacts 失败'))
      .finally(() => setLoading(false))
  }, [taskId])

  return (
    <div className="flex flex-col gap-4">
      <div>
        <div className="text-lg font-semibold text-zinc-50">Result Center</div>
        <div className="mt-1 text-sm text-zinc-400">独立验收产物与版本，不与 Timeline 混在一起。</div>
      </div>

      <Section title="选择任务">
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

      <Section
        title="Artifacts"
        right={
          <Button size="sm" variant="ghost" onClick={() => (taskId ? navigate(`/results?task_id=${taskId}`) : undefined)}>
            Refresh
          </Button>
        }
      >
        {error ? <div className="text-sm text-red-200">{error}</div> : null}
        {!taskId ? <div className="text-sm text-zinc-400">先选择一个 task 才能查看结果。</div> : null}
        {loading ? <div className="text-sm text-zinc-400">加载中…</div> : null}
        {taskId && !loading && list.length === 0 ? <div className="text-sm text-zinc-400">暂无 artifact</div> : null}
        <div className="grid gap-2">
          {list.map((a) => (
            <Link
              key={a.artifact_id}
              to={`/results/${a.artifact_id}`}
              className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2 hover:bg-zinc-800/30"
            >
              <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="text-sm font-medium text-zinc-100">
                    {a.artifact_type} v{a.version}
                  </div>
                  <div className="mt-1 line-clamp-2 text-xs text-zinc-400">{a.summary}</div>
                  <div className="mt-1 text-xs text-zinc-500">status: {a.status}</div>
                </div>
                <div className="shrink-0 text-xs text-zinc-500">{a.artifact_id}</div>
              </div>
            </Link>
          ))}
        </div>
      </Section>

      <Section title="说明">
        <div className="text-sm text-zinc-400">
          Accept/Reject/Continue Refine 等验收动作目前后端尚无对应 API，本页面仅实现查看、版本列表与回滚。
        </div>
      </Section>
    </div>
  )
}
