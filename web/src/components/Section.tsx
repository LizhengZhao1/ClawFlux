import { type ReactNode } from 'react'

import { cn } from '../utils/cn'

export function Section({ title, right, children }: { title: string; right?: ReactNode; children: ReactNode }) {
  return (
    <section className="rounded-2xl border border-zinc-800 bg-zinc-900/30">
      <div className="flex items-center justify-between gap-3 border-b border-zinc-800 px-4 py-3">
        <div className="text-sm font-semibold text-zinc-100">{title}</div>
        {right}
      </div>
      <div className={cn('p-4')}>{children}</div>
    </section>
  )
}

