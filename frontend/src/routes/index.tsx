import { Routes, Route } from 'react-router-dom'
import MainLayout from '../layouts/MainLayout'
import ChatPage from '../pages/ChatPage'
import DocumentPage from '../pages/DocumentPage'
import TicketPage from '../pages/TicketPage'
import TicketDetailPage from '../pages/TicketDetailPage'
import BenchmarkPage from '../pages/BenchmarkPage'
import DashboardPage from '../pages/DashboardPage'

function AppRouter() {
  return (
    <Routes>
      <Route element={<MainLayout />}>
        <Route path="/" element={<ChatPage />} />
        <Route path="/documents" element={<DocumentPage />} />
        <Route path="/tickets" element={<TicketPage />} />
        <Route path="/tickets/:id" element={<TicketDetailPage />} />
        <Route path="/benchmark" element={<BenchmarkPage />} />
        <Route path="/dashboard" element={<DashboardPage />} />
      </Route>
    </Routes>
  )
}

export default AppRouter
