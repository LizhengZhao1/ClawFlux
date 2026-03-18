import { useEffect, useMemo, useState } from 'react'
import { useNavigate } from 'react-router-dom'

import type { TaskSummaryResponse, TaskType } from '../api/types'
import { createLocalTask, createTask, listTasks } from '../api/tasks'
import { Section } from '../components/Section'
import { StatusPill } from '../components/StatusPill'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'
import { Textarea } from '../components/ui/Textarea'
import { formatDateTime } from '../utils/format'

type Mode = 'local' | 'generic'

export function ChatLauncherPage() {
  const navigate = useNavigate()
  const [mode, setMode] = useState<Mode>('local')
  const [taskType, setTaskType] = useState<TaskType>('file_organization')
  const [title, setTitle] = useState('')
  const [goal, setGoal] = useState('')
  const [path, setPath] = useState('')
  const [actor, setActor] = useState('web')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [recent, setRecent] = useState<TaskSummaryResponse[]>([])

  const pathLabel = useMemo(() => {
    if (taskType === 'repo_diagnosis') return 'repo_path'
    return 'target_path'
  }, [taskType])

  async function refreshRecent() {
    const data = await listTasks()
    setRecent(data.slice(0, 6))
  }

  useEffect(() => {
    refreshRecent().catch(() => undefined)
  }, [])

  async function onSubmit() {
    setLoading(true)
    setError(null)
    try {
      if (mode === 'generic') {
        const created = await createTask({ title: title || 'Untitled', goal, type: taskType })
        navigate(`/tasks/${created.task_id}`)
        return
      }
      const created = await createLocalTask(taskType, {
        title: title || 'Untitled',
        goal,
        target_path: taskType === 'repo_diagnosis' ? undefined : path,
        repo_path: taskType === 'repo_diagnosis' ? path : undefined,
      })
      navigate(`/tasks/${created.task_id}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : '创建任务失败')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-start justify-between gap-3">
        <div>
          <div className="text-lg font-semibold text-zinc-50">Chat Launcher</div>
          <div className="mt-1 text-sm text-zinc-400">用一句话发起目标，但主流程在 Tasks/Agents/Results。</div>
        </div>
      </div>

      <Section
        title="发起任务"
        right={
          <div className="flex items-center gap-2">
            <Button
              size="sm"
              variant={mode === 'local' ? 'primary' : 'secondary'}
              onClick={() => setMode('local')}
            >
              Local Task
            </Button>
            <Button
              size="sm"
              variant={mode === 'generic' ? 'primary' : 'secondary'}
              onClick={() => setMode('generic')}
            >
              Generic Task
            </Button>
          </div>
        }
      >
        <div className="grid gap-3 md:grid-cols-2">
          <div>
            <div className="text-xs font-medium text-zinc-300">title</div>
            <div className="mt-1">
              <Input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="例如：整理 Downloads" />
            </div>
          </div>
          <div>
            <div className="text-xs font-medium text-zinc-300">task type</div>
            <div className="mt-1">
              <select
                value={taskType}
                onChange={(e) => setTaskType(e.target.value as TaskType)}
                className="h-10 w-full rounded-xl border border-zinc-800 bg-zinc-900/40 px-3 text-sm text-zinc-100 focus:outline-none focus:ring-2 focus:ring-violet-500/30"
              >
                <option value="file_organization">file_organization</option>
                <option value="document_summary">document_summary</option>
                <option value="repo_diagnosis">repo_diagnosis</option>
              </select>
            </div>
          </div>
        </div>

        {mode === 'local' ? (
          <div className="mt-3">
            <div className="text-xs font-medium text-zinc-300">{pathLabel}</div>
            <div className="mt-1">
              <Input
                value={path}
                onChange={(e) => setPath(e.target.value)}
                placeholder={taskType === 'repo_diagnosis' ? '/path/to/repo' : '/path/to/folder'}
              />
            </div>
          </div>
        ) : null}

        <div className="mt-3">
          <div className="text-xs font-medium text-zinc-300">goal</div>
          <div className="mt-1">
            <Textarea
              value={goal}
              onChange={(e) => setGoal(e.target.value)}
              placeholder="描述你希望系统完成的目标（会进入后端 task.goal）"
            />
          </div>
        </div>

        <div className="mt-3">
          <div className="text-xs font-medium text-zinc-300">actor</div>
          <div className="mt-1">
            <Input value={actor} onChange={(e) => setActor(e.target.value)} />
          </div>
        </div>

        {error ? <div className="mt-3 text-sm text-red-200">{error}</div> : null}

        <div className="mt-4 flex items-center gap-2">
          <Button variant="primary" onClick={onSubmit} disabled={loading || !goal || (mode === 'local' && !path)}>
            {loading ? '提交中…' : '创建任务'}
          </Button>
          <Button variant="ghost" onClick={() => refreshRecent().catch(() => undefined)}>
            刷新最近任务
          </Button>
        </div>
      </Section>

      <Section title="最近任务">
        {recent.length === 0 ? (
          <div className="text-sm text-zinc-400">暂无任务</div>
        ) : (
          <div className="grid gap-2">
            {recent.map((t) => (
              <button
                key={t.task_id}
                onClick={() => navigate(`/tasks/${t.task_id}`)}
                className="flex items-center justify-between gap-3 rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2 text-left text-sm hover:bg-zinc-800/30"
              >
                <div className="min-w-0">
                  <div className="truncate text-zinc-100">{t.title}</div>
                  <div className="mt-1 text-xs text-zinc-500">
                    {t.type} · {t.current_stage} · {t.current_node}
                  </div>
                </div>
                <div className="flex items-center gap-2">
                  <StatusPill label={t.status} />
                  <div className="hidden text-xs text-zinc-500 sm:block">{formatDateTime(t.updated_at)}</div>
                </div>
              </button>
            ))}
          </div>
        )}
      </Section>
    </div>
  )
}

