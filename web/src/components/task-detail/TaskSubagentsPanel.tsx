import { Link } from 'react-router-dom'

import type { SubAgentSummaryResponse } from '../../api/types'
import { formatDateTime } from '../../utils/format'
import { Section } from '../Section'

export function TaskSubagentsPanel({ subagents }: { subagents: SubAgentSummaryResponse[] }) {
  return (
    <Section title="Agent Panel">
      {subagents.length === 0 ? (
        <div className="text-sm text-zinc-400">暂无 subagent</div>
      ) : (
        <div className="grid gap-2">
          {subagents.map((s) => (
            <Link
              key={s.subagent_run_id}
              to={`/agents/${s.subagent_run_id}`}
              className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2 hover:bg-zinc-800/30"
            >
              <div className="flex items-center justify-between gap-3">
                <div className="min-w-0">
                  <div className="truncate text-sm font-medium text-zinc-100">{s.agent_name}</div>
                  <div className="mt-1 text-xs text-zinc-500">
                    {s.agent_role} · {s.status} · {s.current_action || '-'}
                  </div>
                </div>
                <div className="shrink-0 text-right text-xs text-zinc-500">{formatDateTime(s.updated_at)}</div>
              </div>
            </Link>
          ))}
        </div>
      )}
    </Section>
  )
}

