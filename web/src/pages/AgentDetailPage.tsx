import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'

import type { SubAgentRunResponse } from '../api/types'
import { getSubagent } from '../api/subagents'
import { JsonPreview } from '../components/JsonPreview'
import { Section } from '../components/Section'
import { StatusPill } from '../components/StatusPill'
import { Button } from '../components/ui/Button'
import { formatDateTime } from '../utils/format'

export function AgentDetailPage() {
  const params = useParams()
  const subagentRunId = params.subagentRunId || ''
  const [data, setData] = useState<SubAgentRunResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!subagentRunId) return
    getSubagent(subagentRunId)
      .then((d) => setData(d))
      .catch((e) => setError(e instanceof Error ? e.message : '加载 subagent 失败'))
      .finally(() => setLoading(false))
  }, [subagentRunId])

  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center justify-between gap-3">
        <div>
          <div className="text-lg font-semibold text-zinc-50">Subagent Detail</div>
          <div className="mt-1 text-sm text-zinc-400">{subagentRunId}</div>
        </div>
        {data ? (
          <Link to={`/tasks/${data.parent_task_id}`}>
            <Button variant="ghost">回到 Task</Button>
          </Link>
        ) : null}
      </div>

      {error ? <div className="text-sm text-red-200">{error}</div> : null}
      {loading && !data ? <div className="text-sm text-zinc-400">加载中…</div> : null}

      {data ? (
        <>
          <Section
            title="概览"
            right={
              <div className="flex items-center gap-2">
                <StatusPill label={data.status} />
              </div>
            }
          >
            <div className="grid gap-2 sm:grid-cols-3">
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">agent_name</div>
                <div className="truncate text-sm font-medium text-zinc-100">{data.agent_name}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">role</div>
                <div className="truncate text-sm font-medium text-zinc-100">{data.agent_role}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">current_action</div>
                <div className="truncate text-sm font-medium text-zinc-100">{data.current_action || '-'}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">current_step</div>
                <div className="truncate text-sm font-medium text-zinc-100">{data.current_step || '-'}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">started_at</div>
                <div className="truncate text-sm font-medium text-zinc-100">{formatDateTime(data.started_at)}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">updated_at</div>
                <div className="truncate text-sm font-medium text-zinc-100">{formatDateTime(data.updated_at)}</div>
              </div>
            </div>
          </Section>
          <Section title="输入与输出">
            <div className="grid gap-3">
              <div>
                <div className="text-xs font-semibold text-zinc-200">assigned_input</div>
                <div className="mt-1 whitespace-pre-wrap rounded-xl border border-zinc-800 bg-zinc-950/30 p-3 text-sm text-zinc-200">
                  {data.assigned_input || '-'}
                </div>
              </div>
              <div>
                <div className="text-xs font-semibold text-zinc-200">output_artifact_ids</div>
                <JsonPreview value={data.output_artifact_ids} />
              </div>
              {data.error_message ? (
                <div>
                  <div className="text-xs font-semibold text-red-200">error_message</div>
                  <div className="mt-1 whitespace-pre-wrap rounded-xl border border-red-500/20 bg-red-500/10 p-3 text-sm text-red-100">
                    {data.error_message}
                  </div>
                </div>
              ) : null}
            </div>
          </Section>
        </>
      ) : null}
    </div>
  )
}
