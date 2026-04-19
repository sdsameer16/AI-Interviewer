import React, { useState, useEffect } from 'react'
import { ArrowLeft, Play } from 'lucide-react'
import toast from 'react-hot-toast'

const AvatarResponse = ({ prompt, onBack }) => {
  const [videoURL, setVideoURL] = useState(null)
  const [isGenerating, setIsGenerating] = useState(false)
  const [videoReady, setVideoReady] = useState(false)

  useEffect(() => {
    generateAvatarVideo()
  }, [prompt])

  const generateAvatarVideo = async () => {
    setIsGenerating(true)
    try {
      // In production, call Vidnoz API to generate video
      // For now, we'll create a mock response
      
      // Simulate API delay
      await new Promise(resolve => setTimeout(resolve, 3000))
      
      // Mock video generation - replace with actual Vidnoz API call
      const mockVideoUrl = 'https://via.placeholder.com/640x480?text=Avatar+Response'
      setVideoURL(mockVideoUrl)
      setVideoReady(true)
      toast.success('Avatar video ready!')
      
    } catch (error) {
      console.error('Avatar generation error:', error)
      toast.error('Failed to generate avatar video')
    } finally {
      setIsGenerating(false)
    }
  }

  return (
    <div className="space-y-6">
      {/* Back Button */}
      <button
        onClick={onBack}
        className="flex items-center gap-2 text-gray-600 hover:text-gray-900 font-medium"
      >
        <ArrowLeft size={20} />
        Back to Results
      </button>

      {/* Video Container */}
      <div className="bg-white rounded-lg shadow-md overflow-hidden">
        <div className="bg-gray-900 aspect-video flex items-center justify-center">
          {isGenerating ? (
            <div className="text-center">
              <div className="inline-block">
                <div className="w-12 h-12 border-4 border-gray-300 border-t-blue-500 rounded-full animate-spin mx-auto mb-4"></div>
              </div>
              <p className="text-white font-medium">Generating your personalized video...</p>
              <p className="text-gray-400 text-sm mt-2">This may take a moment</p>
            </div>
          ) : videoReady ? (
            <div className="w-full h-full relative bg-black">
              {/* Simulated video player */}
              <div className="w-full h-full flex items-center justify-center bg-gradient-to-br from-gray-900 to-black">
                <div className="text-center">
                  <Play className="w-16 h-16 text-white mx-auto mb-4" />
                  <p className="text-white font-semibold mb-2">Avatar Feedback Ready</p>
                  <p className="text-gray-400 text-sm">Click play to watch your personalized feedback</p>
                </div>
              </div>
            </div>
          ) : null}
        </div>
      </div>

      {/* Feedback Prompt */}
      <div className="bg-blue-50 rounded-lg shadow-md p-6 border-l-4 border-blue-500">
        <h3 className="text-lg font-semibold text-blue-900 mb-3">What the Avatar Will Say</h3>
        <p className="text-gray-800 leading-relaxed italic">
          "{prompt}"
        </p>
      </div>

      {/* Info Box */}
      <div className="bg-yellow-50 rounded-lg shadow-md p-6 border-l-4 border-yellow-500">
        <h3 className="text-lg font-semibold text-yellow-900 mb-2">About Avatar Responses</h3>
        <p className="text-gray-800">
          This personalized avatar response is generated using AI technology (Vidnoz) to simulate a real interviewer providing feedback on your answer. The feedback is based on your evaluation score and areas for improvement.
        </p>
      </div>

      {/* Action Buttons */}
      <div className="flex gap-4 justify-center">
        <button
          onClick={generateAvatarVideo}
          disabled={isGenerating}
          className="flex items-center justify-center gap-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg transition"
        >
          <Play size={20} />
          {isGenerating ? 'Generating...' : 'Regenerate Video'}
        </button>
        
        <button
          onClick={onBack}
          className="flex items-center justify-center gap-2 bg-gray-600 hover:bg-gray-700 text-white font-semibold py-3 px-6 rounded-lg transition"
        >
          <ArrowLeft size={20} />
          Back
        </button>
      </div>

      {/* Implementation Notes */}
      <div className="bg-gray-50 rounded-lg p-6 text-sm text-gray-600 border border-gray-200">
        <h4 className="font-semibold text-gray-900 mb-2">Integration Note</h4>
        <p>
          To enable Vidnoz avatar video generation, set VIDNOZ_API_KEY and VIDNOZ_AVATAR_ID in your environment variables. 
          The backend will then generate personalized video responses for each evaluation.
        </p>
      </div>
    </div>
  )
}

export default AvatarResponse
