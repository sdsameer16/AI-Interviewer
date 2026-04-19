import React, { useState } from 'react'

const EvaluationForm = ({ onSubmit, loading, initialData }) => {
  const [formData, setFormData] = useState(initialData || {
    role: '',
    question: '',
    answer: ''
  })

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    onSubmit(formData)
  }

  return (
    <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow-md p-8">
      <h2 className="text-2xl font-bold text-gray-900 mb-6">Interview Details</h2>

      <div className="space-y-6">
        {/* Role */}
        <div>
          <label htmlFor="role" className="block text-sm font-medium text-gray-700 mb-2">
            Job Role (Optional)
          </label>
          <input
            id="role"
            name="role"
            type="text"
            placeholder="e.g., Senior Backend Engineer"
            value={formData.role}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        {/* Question */}
        <div>
          <label htmlFor="question" className="block text-sm font-medium text-gray-700 mb-2">
            Interview Question <span className="text-red-500">*</span>
          </label>
          <textarea
            id="question"
            name="question"
            required
            placeholder="Enter the interview question..."
            rows="4"
            value={formData.question}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        {/* Answer */}
        <div>
          <label htmlFor="answer" className="block text-sm font-medium text-gray-700 mb-2">
            Your Answer <span className="text-red-500">*</span>
          </label>
          <textarea
            id="answer"
            name="answer"
            required
            placeholder="Type or paste your interview answer here..."
            rows="8"
            value={formData.answer}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
          <p className="mt-2 text-sm text-gray-500">
            Minimum 20 characters. {formData.answer.length} characters
          </p>
        </div>

        {/* Submit Button */}
        <div className="flex gap-4">
          <button
            type="submit"
            disabled={loading || !formData.question || !formData.answer}
            className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg transition"
          >
            {loading ? 'Evaluating...' : 'Evaluate Answer'}
          </button>
        </div>
      </div>
    </form>
  )
}

export default EvaluationForm
