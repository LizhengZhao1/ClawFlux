import { type ButtonHTMLAttributes } from 'react'

import { cn } from '../../utils/cn'

type Props = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary' | 'danger' | 'ghost'
  size?: 'sm' | 'md'
}

export function Button({
  className,
  variant = 'secondary',
  size = 'md',
  disabled,
  ...props
}: Props) {
  return (
    <button
      disabled={disabled}
      className={cn(
        'inline-flex items-center justify-center gap-2 rounded-xl border text-sm font-medium transition',
        size === 'sm' ? 'h-8 px-3' : 'h-10 px-4',
        variant === 'primary' &&
          'border-violet-500/40 bg-violet-500/15 text-violet-100 hover:bg-violet-500/20',
        variant === 'secondary' &&
          'border-zinc-800 bg-zinc-900/40 text-zinc-100 hover:bg-zinc-800/50',
        variant === 'danger' && 'border-red-500/30 bg-red-500/10 text-red-100 hover:bg-red-500/15',
        variant === 'ghost' && 'border-transparent bg-transparent text-zinc-200 hover:bg-zinc-800/40',
        disabled && 'cursor-not-allowed opacity-50 hover:bg-inherit',
        className
      )}
      {...props}
    />
  )
}

