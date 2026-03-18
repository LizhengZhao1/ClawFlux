import type { EventResponse } from '../../api/types'
import { formatDateTime } from '../../utils/format'
import { JsonPreview } from '../JsonPreview'
import { Section } from '../Section'

export function TaskTimeline({ timeline }: { timeline: EventResponse[] }) {
  const ordered = timeline
    .slice()
    .sort((a, b) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime())

  return (
    <Section title="Timeline">
      {ordered.length === 0 ? (
        <div className="text-sm text-zinc-400">暂无事件</div>
      ) : (
        <div className="max-h-[520px] overflow-auto rounded-xl border border-zinc-800">
          {ordered.map((ev) => (
            <div key={ev.event_id} className="border-b border-zinc-800 px-3 py-2">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="text-xs font-medium text-zinc-200">{ev.event_type}</div>
                <div className="text-xs text-zinc-500">{formatDateTime(ev.created_at)}</div>
              </div>
              <div className="mt-1">
                <JsonPreview value={ev.payload} />
              </div>
            </div>
          ))}
        </div>
      )}
    </Section>
  )
}

