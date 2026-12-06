import { Navigate, Route, Routes } from 'react-router-dom'
import AdsPage from './pages/AdsPage'
import AdminLayout from './components/layout/AdminLayout'

function App() {

  return (
    <Routes>
      <Route element={<AdminLayout />}>
        <Route index element={<Navigate to="/ads" replace />} />
        <Route path='/ads' element={<AdsPage />} />
        <Route path='*' element={<Navigate to="/ads" replace />} />
      </Route>
    </Routes>
  )
}

export default App
