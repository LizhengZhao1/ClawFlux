import { Bot, Boxes, ClipboardList, MessageSquare, Package } from 'lucide-react'
import type { ComponentType } from 'react'
import { Link } from 'react-router-dom'

import { cn } from '../utils/cn'

type NavItem = {
  label: string
  to: string
  icon: ComponentType<{ className?: string }>
}

const items: NavItem[] = [
  { label: 'Chat', to: '/chat', icon: MessageSquare },
  { label: 'Tasks', to: '/tasks', icon: ClipboardList },
  { label: 'Agents', to: '/agents', icon: Bot },
  { label: 'Results', to: '/results', icon: Package },
]

export function Sidebar({ activePath }: { activePath: string }) {
  return (
    <aside className="w-60 shrink-0">
      <div className="rounded-2xl border border-zinc-800 bg-zinc-900/40 p-4">
        <div className="mb-4 flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-xl bg-violet-500/15 text-violet-200">
            <Boxes className="h-4 w-4" />
          </div>
          <div className="min-w-0">
            <div className="text-sm font-semibold text-zinc-100">Local Assistant</div>
            <div className="text-xs text-zinc-400">Web Console</div>
          </div>
        </div>
        <nav className="flex flex-col gap-1">
          {items.map((item) => {
            const isActive = activePath === item.to || activePath.startsWith(item.to + '/')
            const Icon = item.icon
            return (
              <Link
                key={item.to}
                to={item.to}
                className={cn(
                  'flex items-center gap-2 rounded-xl px-3 py-2 text-sm transition',
                  isActive
                    ? 'bg-zinc-800/60 text-zinc-50'
                    : 'text-zinc-300 hover:bg-zinc-800/40 hover:text-zinc-50'
                )}
              >
                <Icon className="h-4 w-4" />
                <span>{item.label}</span>
              </Link>
            )
          })}
        </nav>
        <div className="mt-4 rounded-xl border border-zinc-800 bg-zinc-950/40 p-3">
          <div className="text-xs font-medium text-zinc-200">使用说明</div>
          <div className="mt-1 text-xs text-zinc-400">
            Chat 只负责发起任务。主操作在 Tasks/Agents/Results。
          </div>
        </div>
      </div>
    </aside>
  )
}
