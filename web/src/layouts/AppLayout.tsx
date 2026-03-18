import { Outlet, useLocation } from 'react-router-dom'

import { Sidebar } from '../components/Sidebar'

export function AppLayout() {
  const location = useLocation()

  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-100">
      <div className="mx-auto flex w-full max-w-7xl gap-6 px-4 py-6">
        <Sidebar activePath={location.pathname} />
        <main className="min-w-0 flex-1">
          <Outlet />
        </main>
      </div>
    </div>
  )
}

