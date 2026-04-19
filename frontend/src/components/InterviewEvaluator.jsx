import React, { useState, useRef } from 'react'
import toast from 'react-hot-toast'
import axios from 'axios'
import VoiceRecorder from './VoiceRecorder'
import EvaluationForm from './EvaluationForm'
import EvaluationResult from './EvaluationResult'
import AvatarVideoDisplay from './AvatarVideoDisplay'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001'

const InterviewEvaluator = () => {
  const [step, setStep] = useState('input') // input, result, video
  const [loading, setLoading] = useState(false)
  const [evaluation, setEvaluation] = useState(null)
  const [showVideoModal, setShowVideoModal] = useState(false)
  const [formData, setFormData] = useState({
    role: '',
    question: '',
    answer: ''
  })

  const handleFormSubmit = async (data) => {
    setFormData(data)
    await evaluateAnswer(data)
  }

  const handleVoiceTranscript = (transcript) => {
    setFormData(prev => ({
      ...prev,
      answer: transcript
    }))
  }

  const evaluateAnswer = async (data) => {
    if (!data.answer || data.answer.trim().length < 20) {
      toast.error('Answer must be at least 20 characters')
      return
    }

    setLoading(true)
    try {
      const response = await axios.post(`${API_BASE_URL}/evaluate`, {
        role: data.role || 'Software Engineer',
        question: data.question,
        answer: data.answer
      })

      setEvaluation(response.data)
      setStep('result')
      toast.success('Evaluation complete!')
    } catch (error) {
      console.error('Evaluation error:', error)
      toast.error(error.response?.data?.detail || 'Evaluation failed')
    } finally {
      setLoading(false)
    }
  }

  const handleViewAvatar = () => {
    setShowVideoModal(true)
  }

  const handleCloseVideo = () => {
    setShowVideoModal(false)
  }

  const handleReset = () => {
    setStep('input')
    setEvaluation(null)
    setFormData({ role: '', question: '', answer: '' })
    setShowVideoModal(false)
  }

  return (
    <div className="min-h-screen py-8 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            AI Interview Evaluator
          </h1>
          <p className="text-gray-600 text-lg">
            Get instant feedback on your technical interview responses
          </p>
        </div>

        {/* Main Content */}
        {step === 'input' && (
          <div className="space-y-6">
            <EvaluationForm 
              onSubmit={handleFormSubmit}
              loading={loading}
              initialData={formData}
            />
            
            <div className="bg-white rounded-lg shadow-md p-6">
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                Or Use Voice Input
              </h2>
              <VoiceRecorder 
                onTranscript={handleVoiceTranscript}
                placeholder="Click to start recording your answer..."
              />
            </div>
          </div>
        )}

        {step === 'result' && evaluation && (
          <div className="space-y-6">
            <EvaluationResult 
              evaluation={evaluation}
              formData={formData}
              onViewAvatar={handleViewAvatar}
              onReset={handleReset}
            />
          </div>
        )}

        {/* Video Modal */}
        {showVideoModal && evaluation && (
          <AvatarVideoDisplay 
            evaluation={evaluation}
            formData={formData}
            onClose={handleCloseVideo}
          />
        )}
      </div>
    </div>
  )
}

export default InterviewEvaluator
