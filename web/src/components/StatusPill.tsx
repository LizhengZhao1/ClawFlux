import { cn } from '../utils/cn'

export function StatusPill({ label }: { label: string }) {
  const s = label.toLowerCase()
  const color =
    s.includes('waiting')
      ? 'border-amber-500/30 bg-amber-500/10 text-amber-100'
      : s.includes('failed')
        ? 'border-red-500/30 bg-red-500/10 text-red-100'
        : s.includes('paused')
          ? 'border-zinc-600/40 bg-zinc-800/40 text-zinc-200'
          : s.includes('completed') || s.includes('accepted')
            ? 'border-emerald-500/30 bg-emerald-500/10 text-emerald-100'
            : 'border-sky-500/30 bg-sky-500/10 text-sky-100'

  return (
    <span
      className={cn(
        'inline-flex h-6 items-center rounded-full border px-2 text-xs font-medium',
        color
      )}
    >
      {label}
    </span>
  )
}

