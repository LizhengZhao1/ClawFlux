import { useMemo, useState } from 'react'

import { JsonPreview } from '../JsonPreview'
import { Section } from '../Section'
import { Button } from '../ui/Button'
import { Textarea } from '../ui/Textarea'

type ApprovalItem = { request: unknown; decision: 'approve' | 'reject' }

export function TaskHitlPanel({
  needsUserInput,
  openQuestions,
  onSubmitInput,
  needsApproval,
  approvalItems,
  onUpdateApproval,
  onSubmitApproval,
}: {
  needsUserInput: boolean
  openQuestions: string[]
  onSubmitInput: (answers: Record<string, string>) => void
  needsApproval: boolean
  approvalItems: ApprovalItem[]
  onUpdateApproval: (idx: number, decision: 'approve' | 'reject') => void
  onSubmitApproval: () => void
}) {
  const [answers, setAnswers] = useState<Record<string, string>>({})

  const canSubmitInput = useMemo(() => {
    if (!needsUserInput) return false
    if (openQuestions.length === 0) return false
    return openQuestions.every((q) => (answers[q] || '').trim().length > 0)
  }, [answers, needsUserInput, openQuestions])

  return (
    <Section title="人工干预">
      <div className="grid gap-3">
        <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 p-3">
          <div className="text-xs font-semibold text-zinc-200">need_user_input</div>
          <div className="mt-1 text-xs text-zinc-400">{needsUserInput ? 'true' : 'false'}</div>
        </div>
        {needsUserInput ? (
          <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 p-3">
            <div className="text-xs font-semibold text-zinc-200">Open Questions</div>
            <div className="mt-2 grid gap-2">
              {openQuestions.length === 0 ? (
                <div className="text-sm text-zinc-400">暂无问题</div>
              ) : (
                openQuestions.map((q) => (
                  <div key={q} className="rounded-xl border border-zinc-800 bg-zinc-900/30 p-3">
                    <div className="text-xs text-zinc-300">{q}</div>
                    <div className="mt-2">
                      <Textarea
                        value={answers[q] || ''}
                        onChange={(e) => setAnswers((prev) => ({ ...prev, [q]: e.target.value }))}
                        placeholder="你的补料…"
                      />
                    </div>
                  </div>
                ))
              )}
            </div>
            <div className="mt-3">
              <Button
                variant="primary"
                onClick={() => onSubmitInput(answers)}
                disabled={!canSubmitInput}
              >
                Submit Input
              </Button>
            </div>
          </div>
        ) : null}

        <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 p-3">
          <div className="text-xs font-semibold text-zinc-200">need_approval</div>
          <div className="mt-1 text-xs text-zinc-400">{needsApproval ? 'true' : 'false'}</div>
        </div>
        {needsApproval ? (
          <div className="rounded-xl border border-zinc-800 bg-zinc-950/30 p-3">
            <div className="text-xs font-semibold text-zinc-200">Approval Requests</div>
            <div className="mt-2 grid gap-2">
              {approvalItems.length === 0 ? (
                <div className="text-sm text-zinc-400">暂无审批项</div>
              ) : (
                approvalItems.map((item, idx) => (
                  <div key={idx} className="rounded-xl border border-zinc-800 bg-zinc-900/30 p-3">
                    <div className="text-xs text-zinc-300">request</div>
                    <div className="mt-1">
                      <JsonPreview value={item.request} />
                    </div>
                    <div className="mt-2 flex items-center gap-2">
                      <Button
                        size="sm"
                        variant={item.decision === 'approve' ? 'primary' : 'secondary'}
                        onClick={() => onUpdateApproval(idx, 'approve')}
                      >
                        Approve
                      </Button>
                      <Button
                        size="sm"
                        variant={item.decision === 'reject' ? 'danger' : 'secondary'}
                        onClick={() => onUpdateApproval(idx, 'reject')}
                      >
                        Reject
                      </Button>
                    </div>
                  </div>
                ))
              )}
            </div>
            <div className="mt-3">
              <Button variant="primary" onClick={onSubmitApproval} disabled={approvalItems.length === 0}>
                Submit Approval
              </Button>
            </div>
          </div>
        ) : null}
      </div>
    </Section>
  )
}

