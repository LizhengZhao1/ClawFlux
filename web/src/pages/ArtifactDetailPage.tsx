import { useCallback, useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'

import type { ArtifactResponse } from '../api/types'
import { getResult, listResultVersions, rollbackResult } from '../api/results'
import { JsonPreview } from '../components/JsonPreview'
import { Section } from '../components/Section'
import { Button } from '../components/ui/Button'
import { Input } from '../components/ui/Input'

export function ArtifactDetailPage() {
  const params = useParams()
  const artifactId = params.artifactId || ''
  const [data, setData] = useState<ArtifactResponse | null>(null)
  const [versions, setVersions] = useState<ArtifactResponse[]>([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [actor, setActor] = useState('web')
  const [reason, setReason] = useState('')

  const refresh = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const d = await getResult(artifactId)
      setData(d)
      const v = await listResultVersions(artifactId)
      setVersions(v)
    } catch (e) {
      setError(e instanceof Error ? e.message : '加载 artifact 失败')
    } finally {
      setLoading(false)
    }
  }, [artifactId])

  useEffect(() => {
    if (!artifactId) return
    refresh().catch(() => undefined)
  }, [artifactId, refresh])

  async function onRollback() {
    await rollbackResult(artifactId, reason, actor)
    await refresh()
  }

  return (
    <div className="flex flex-col gap-4">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <div className="text-lg font-semibold text-zinc-50">Artifact Detail</div>
          <div className="mt-1 text-sm text-zinc-400">{artifactId}</div>
        </div>
        {data ? (
          <Link to={`/results?task_id=${data.task_id}`}>
            <Button variant="ghost">回到 Result Center</Button>
          </Link>
        ) : null}
      </div>

      {error ? <div className="text-sm text-red-200">{error}</div> : null}
      {loading && !data ? <div className="text-sm text-zinc-400">加载中…</div> : null}

      {data ? (
        <>
          <Section title="Artifact">
            <div className="grid gap-2 sm:grid-cols-3">
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">artifact_type</div>
                <div className="text-sm font-medium text-zinc-100">{data.artifact_type}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">version</div>
                <div className="text-sm font-medium text-zinc-100">{data.version}</div>
              </div>
              <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 px-3 py-2">
                <div className="text-xs text-zinc-500">status</div>
                <div className="text-sm font-medium text-zinc-100">{data.status}</div>
              </div>
            </div>
            <div className="mt-3">
              <div className="text-xs font-semibold text-zinc-200">summary</div>
              <div className="mt-1 whitespace-pre-wrap rounded-xl border border-zinc-800 bg-zinc-950/30 p-3 text-sm text-zinc-200">
                {data.summary}
              </div>
            </div>
            <div className="mt-3">
              <div className="text-xs font-semibold text-zinc-200">content_ref</div>
              <div className="mt-1 rounded-xl border border-zinc-800 bg-zinc-950/30 p-3 text-sm text-zinc-200">
                {data.content_ref}
              </div>
            </div>
          </Section>

          <Section title="Versions">
            <JsonPreview value={versions.map((v) => ({ version: v.version, artifact_id: v.artifact_id, status: v.status }))} />
          </Section>

          <Section title="Artifact Rollback">
            <div className="grid gap-2">
              <div>
                <div className="text-xs text-zinc-400">actor</div>
                <Input value={actor} onChange={(e) => setActor(e.target.value)} />
              </div>
              <div>
                <div className="text-xs text-zinc-400">reason</div>
                <Input value={reason} onChange={(e) => setReason(e.target.value)} placeholder="why rollback" />
              </div>
              <div className="flex items-center gap-2">
                <Button variant="danger" onClick={() => onRollback().catch(() => undefined)} disabled={!reason.trim()}>
                  Rollback
                </Button>
                <Button variant="secondary" disabled>
                  Accept
                </Button>
                <Button variant="secondary" disabled>
                  Reject
                </Button>
              </div>
            </div>
          </Section>
        </>
      ) : null}
    </div>
  )
}
