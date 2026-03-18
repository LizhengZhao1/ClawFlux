import { Navigate, Route, Routes } from 'react-router-dom'

import { AppLayout } from './layouts/AppLayout'
import { AgentDetailPage } from './pages/AgentDetailPage'
import { AgentsPage } from './pages/AgentsPage'
import { ArtifactDetailPage } from './pages/ArtifactDetailPage'
import { ChatLauncherPage } from './pages/ChatLauncherPage'
import { NotFoundPage } from './pages/NotFoundPage'
import { ResultsPage } from './pages/ResultsPage'
import { TaskBoardPage } from './pages/TaskBoardPage'
import { TaskDetailPage } from './pages/TaskDetailPage'

export default function App() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route path="/" element={<Navigate to="/tasks" replace />} />
        <Route path="/chat" element={<ChatLauncherPage />} />
        <Route path="/tasks" element={<TaskBoardPage />} />
        <Route path="/tasks/:taskId" element={<TaskDetailPage />} />
        <Route path="/agents" element={<AgentsPage />} />
        <Route path="/agents/:subagentRunId" element={<AgentDetailPage />} />
        <Route path="/results" element={<ResultsPage />} />
        <Route path="/results/:artifactId" element={<ArtifactDetailPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Route>
    </Routes>
  )
}
