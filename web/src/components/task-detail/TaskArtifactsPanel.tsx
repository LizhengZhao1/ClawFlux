import { Link } from 'react-router-dom'

import type { ArtifactSummaryResponse } from '../../api/types'
import { Section } from '../Section'

export function TaskArtifactsPanel({ artifacts }: { artifacts: ArtifactSummaryResponse[] }) {
  return (
    <Section title="中间结果预览">
      {artifacts.length === 0 ? (
        <div className="text-sm text-zinc-400">暂无产物</div>
      ) : (
        <div className="grid gap-2">
          {artifacts.map((a) => (
            <Link
              key={a.artifact_id}
              to={`/results/${a.artifact_id}`}
              className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2 hover:bg-zinc-800/30"
            >
              <div className="text-xs text-zinc-500">{a.artifact_type} v{a.version}</div>
              <div className="mt-1 line-clamp-2 text-sm text-zinc-200">{a.summary}</div>
            </Link>
          ))}
        </div>
      )}
    </Section>
  )
}

