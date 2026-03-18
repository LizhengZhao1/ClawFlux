import { Link } from 'react-router-dom'

import { Button } from '../components/ui/Button'

export function NotFoundPage() {
  return (
    <div className="rounded-2xl border border-zinc-800 bg-zinc-900/30 p-6">
      <div className="text-sm font-semibold text-zinc-50">页面不存在</div>
      <div className="mt-2 text-sm text-zinc-400">请从侧边栏进入有效页面。</div>
      <div className="mt-4">
        <Link to="/tasks">
          <Button variant="primary">回到 Tasks</Button>
        </Link>
      </div>
    </div>
  )
}

