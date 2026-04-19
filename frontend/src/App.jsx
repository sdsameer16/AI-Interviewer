import './App.css'
import { Toaster } from 'react-hot-toast'
import AdvancedInterviewFlow from './components/AdvancedInterviewFlow'

function App() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-purple-900 to-gray-900">
      <Toaster position="top-right" />
      <AdvancedInterviewFlow />
    </div>
  )
}

export default App
