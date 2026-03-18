import { useMemo, useState } from 'react'

import type { RollbackPointResponse } from '../../api/types'
import { formatDateTime } from '../../utils/format'
import { Section } from '../Section'
import { Button } from '../ui/Button'
import { Input } from '../ui/Input'

export function TaskControlPanel({
  rollbackPoints,
  onPause,
  onResume,
  onRetry,
  onStop,
  onRollback,
}: {
  rollbackPoints: RollbackPointResponse[]
  onPause: () => void
  onResume: () => void
  onRetry: () => void
  onStop: () => void
  onRollback: (checkpointId: string, reason: string) => void
}) {
  const [checkpointId, setCheckpointId] = useState(rollbackPoints[0]?.checkpoint_id || '')
  const [reason, setReason] = useState('')
  const current = useMemo(
    () => rollbackPoints.find((p) => p.checkpoint_id === checkpointId) || null,
    [checkpointId, rollbackPoints]
  )

  return (
    <Section title="控制区">
      <div className="grid gap-3">
        <div className="grid grid-cols-2 gap-2">
          <Button variant="secondary" onClick={onPause}>
            Pause
          </Button>
          <Button variant="secondary" onClick={onResume}>
            Resume
          </Button>
          <Button variant="secondary" onClick={onRetry}>
            Retry
          </Button>
          <Button variant="secondary" onClick={onStop}>
            Stop
          </Button>
        </div>

        <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 p-3">
          <div className="text-xs font-semibold text-zinc-200">Checkpoint Rollback</div>
          <div className="mt-2">
            <select
              value={checkpointId}
              onChange={(e) => setCheckpointId(e.target.value)}
              className="h-10 w-full rounded-xl border border-zinc-800 bg-zinc-900/40 px-3 text-sm text-zinc-100"
            >
              {rollbackPoints.map((p) => (
                <option key={p.checkpoint_id} value={p.checkpoint_id}>
                  {p.node_name} · {formatDateTime(p.created_at)}
                </option>
              ))}
            </select>
          </div>
          <div className="mt-2 text-xs text-zinc-500">{current?.summary || ''}</div>
          <div className="mt-2">
            <Input value={reason} onChange={(e) => setReason(e.target.value)} placeholder="reason" />
          </div>
          <div className="mt-2">
            <Button
              variant="danger"
              onClick={() => onRollback(checkpointId, reason)}
              disabled={!checkpointId}
            >
              Rollback
            </Button>
          </div>
        </div>
      </div>
    </Section>
  )
}

