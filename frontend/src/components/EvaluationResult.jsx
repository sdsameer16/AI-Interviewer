import React from 'react'
import { ArrowLeft, RefreshCw, Video } from 'lucide-react'

const EvaluationResult = ({ evaluation, formData, onViewAvatar, onReset }) => {
  const getScoreBadgeColor = (score) => {
    if (score >= 8.5) return 'bg-green-500'
    if (score >= 7) return 'bg-blue-500'
    if (score >= 5) return 'bg-yellow-500'
    return 'bg-red-500'
  }

  const getAIProbabilityColor = (prob) => {
    if (prob < 0.3) return 'bg-green-100 text-green-800'
    if (prob < 0.6) return 'bg-yellow-100 text-yellow-800'
    return 'bg-red-100 text-red-800'
  }

  return (
    <div className="space-y-6">
      {/* Back Button */}
      <button
        onClick={onReset}
        className="flex items-center gap-2 text-gray-600 hover:text-gray-900 font-medium"
      >
        <ArrowLeft size={20} />
        New Evaluation
      </button>

      {/* Main Score */}
      <div className="bg-white rounded-lg shadow-md p-8 text-center">
        <p className="text-gray-600 text-lg mb-2">Your Score</p>
        <div className={`inline-block ${getScoreBadgeColor(evaluation.score)} text-white px-6 py-4 rounded-lg text-4xl font-bold`}>
          {evaluation.score}/10
        </div>
      </div>

      {/* Score Interpretation */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Question & Answer Preview */}
        <div className="bg-white rounded-lg shadow-md p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-3">Question</h3>
          <p className="text-gray-700 line-clamp-4">{formData.question}</p>
        </div>

        <div className="bg-white rounded-lg shadow-md p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-3">Your Answer (Preview)</h3>
          <p className="text-gray-700 line-clamp-4">{formData.answer}</p>
        </div>
      </div>

      {/* Feedback */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Strengths */}
        <div className="bg-green-50 rounded-lg shadow-md p-6 border-l-4 border-green-500">
          <h3 className="text-lg font-semibold text-green-700 mb-3">✓ Strengths</h3>
          <p className="text-gray-800">{evaluation.strengths}</p>
        </div>

        {/* Weaknesses */}
        <div className="bg-red-50 rounded-lg shadow-md p-6 border-l-4 border-red-500">
          <h3 className="text-lg font-semibold text-red-700 mb-3">✗ Areas to Improve</h3>
          <p className="text-gray-800">{evaluation.weakness}</p>
        </div>
      </div>

      {/* AI Detection */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">AI Detection Analysis</h3>
        
        <div className="space-y-4">
          {/* Probability */}
          <div>
            <div className="flex justify-between items-center mb-2">
              <span className="text-gray-700 font-medium">AI-Generated Probability</span>
              <span className={`px-3 py-1 rounded-full font-semibold ${getAIProbabilityColor(evaluation.ai_probability)}`}>
                {(evaluation.ai_probability * 100).toFixed(0)}%
              </span>
            </div>
            <div className="w-full bg-gray-200 rounded-full h-3">
              <div
                className={`h-3 rounded-full ${getScoreBadgeColor(10 - evaluation.ai_probability * 10)}`}
                style={{ width: `${evaluation.ai_probability * 100}%` }}
              />
            </div>
          </div>

          {/* Style Classification */}
          <div>
            <p className="text-gray-700 font-medium mb-2">Response Style</p>
            <div className="inline-block bg-blue-100 text-blue-800 px-3 py-1 rounded-full font-medium">
              {evaluation.style_classification}
            </div>
          </div>

          {/* Reason */}
          <div>
            <p className="text-gray-700 font-medium mb-2">Analysis</p>
            <p className="text-gray-700 bg-gray-50 p-3 rounded">{evaluation.ai_reason}</p>
          </div>
        </div>
      </div>

      {/* Avatar Response */}
      <div className="bg-gradient-to-r from-purple-50 to-blue-50 rounded-lg shadow-md p-6 text-center">
        <h3 className="text-lg font-semibold text-gray-900 mb-3">Get Personalized Feedback</h3>
        <p className="text-gray-700 mb-4">
          See an AI avatar provide real-time feedback on your interview answer
        </p>
        <button
          onClick={onViewAvatar}
          className="flex items-center justify-center gap-2 bg-purple-600 hover:bg-purple-700 text-white font-semibold py-3 px-6 rounded-lg transition w-full md:w-auto mx-auto"
        >
          <Video size={20} />
          View Avatar Response
        </button>
      </div>

      {/* Action Buttons */}
      <div className="flex gap-4 justify-center">
        <button
          onClick={onReset}
          className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-6 rounded-lg transition"
        >
          <RefreshCw size={20} />
          Evaluate Another
        </button>
      </div>
    </div>
  )
}

export default EvaluationResult
