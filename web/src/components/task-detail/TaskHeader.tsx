import { Link } from 'react-router-dom'

import type { TaskDetailResponse } from '../../api/types'
import { formatDateTime } from '../../utils/format'
import { Section } from '../Section'
import { StatusPill } from '../StatusPill'
import { Button } from '../ui/Button'

export function TaskHeader({ task }: { task: TaskDetailResponse }) {
  const rows = [
    { k: 'task_id', v: task.task_id },
    { k: 'type', v: task.type },
    { k: 'status', v: task.status },
    { k: 'stage', v: task.current_stage },
    { k: 'node', v: task.current_node },
    { k: 'progress', v: `${Math.round(task.progress * 100)}%` },
    { k: 'risk', v: task.risk_level },
    { k: 'created_at', v: formatDateTime(task.created_at) },
    { k: 'updated_at', v: formatDateTime(task.updated_at) },
  ]

  return (
    <Section
      title="任务头部"
      right={
        <div className="flex items-center gap-2">
          <StatusPill label={task.status} />
          <Link to={`/results?task_id=${task.task_id}`}>
            <Button size="sm" variant="secondary">
              View Results
            </Button>
          </Link>
        </div>
      }
    >
      <div className="grid gap-3">
        <div>
          <div className="text-sm font-semibold text-zinc-50">{task.title}</div>
          <div className="mt-1 whitespace-pre-wrap text-sm text-zinc-300">{task.goal}</div>
        </div>
        <div className="grid gap-2 sm:grid-cols-3">
          {rows.map((row) => (
            <div key={row.k} className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
              <div className="text-xs text-zinc-500">{row.k}</div>
              <div className="truncate text-sm font-medium text-zinc-100">{row.v}</div>
            </div>
          ))}
        </div>
      </div>
    </Section>
  )
}

