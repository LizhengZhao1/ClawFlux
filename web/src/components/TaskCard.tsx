import { ArrowRight, Pause, Play, RefreshCw } from 'lucide-react'
import { Link } from 'react-router-dom'

import type { TaskSummaryResponse } from '../api/types'
import { formatDateTime } from '../utils/format'
import { StatusPill } from './StatusPill'
import { Button } from './ui/Button'

export function TaskCard({
  task,
  onPause,
  onResume,
  onRetry,
}: {
  task: TaskSummaryResponse
  onPause: (taskId: string) => void
  onResume: (taskId: string) => void
  onRetry: (taskId: string) => void
}) {
  const canPause = task.status === 'Running'
  const canResume = task.status === 'Paused'

  return (
    <div className="rounded-2xl border border-zinc-800 bg-zinc-900/30 p-4">
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-2">
            <div className="truncate text-sm font-semibold text-zinc-50">{task.title}</div>
            <StatusPill label={task.status} />
          </div>
          <div className="mt-1 flex flex-wrap gap-x-4 gap-y-1 text-xs text-zinc-400">
            <span>type: {task.type}</span>
            <span>stage: {task.current_stage}</span>
            <span>node: {task.current_node}</span>
            <span>risk: {task.risk_level}</span>
          </div>
        </div>
        <div className="shrink-0 text-right text-xs text-zinc-400">{formatDateTime(task.updated_at)}</div>
      </div>

      <div className="mt-3 grid grid-cols-2 gap-2 text-xs text-zinc-300 sm:grid-cols-4">
        <div className="rounded-xl border border-zinc-800 bg-zinc-950/40 px-3 py-2">
          <div className="text-zinc-500">progress</div>
          <div className="font-medium text-zinc-100">{Math.round(task.progress * 100)}%</div>
        </div>
        <div className="rounded-xl border border-zinc-800 bg-zinc-950/40 px-3 py-2">
          <div className="text-zinc-500">needs</div>
          <div className="font-medium text-zinc-100">
            {task.needs_user_input ? 'input' : task.needs_approval ? 'approval' : '-'}
          </div>
        </div>
        <div className="rounded-xl border border-zinc-800 bg-zinc-950/40 px-3 py-2">
          <div className="text-zinc-500">rollback</div>
          <div className="font-medium text-zinc-100">{task.has_rollback_points ? 'yes' : 'no'}</div>
        </div>
        <div className="rounded-xl border border-zinc-800 bg-zinc-950/40 px-3 py-2">
          <div className="text-zinc-500">active agents</div>
          <div className="font-medium text-zinc-100">{task.active_subagent_count ?? '-'}</div>
        </div>
      </div>

      <div className="mt-3 flex flex-wrap items-center gap-2">
        <Link to={`/tasks/${task.task_id}`} className="inline-flex">
          <Button variant="primary" size="sm">
            查看详情
            <ArrowRight className="h-4 w-4" />
          </Button>
        </Link>
        <Button
          size="sm"
          variant="secondary"
          onClick={() => (canPause ? onPause(task.task_id) : onResume(task.task_id))}
          disabled={!canPause && !canResume}
        >
          {canPause ? (
            <>
              <Pause className="h-4 w-4" />
              Pause
            </>
          ) : (
            <>
              <Play className="h-4 w-4" />
              Resume
            </>
          )}
        </Button>
        <Button size="sm" variant="ghost" onClick={() => onRetry(task.task_id)}>
          <RefreshCw className="h-4 w-4" />
          Retry
        </Button>
        <Link to={`/results?task_id=${task.task_id}`} className="inline-flex">
          <Button size="sm" variant="ghost">
            View Results
          </Button>
        </Link>
      </div>
    </div>
  )
}

