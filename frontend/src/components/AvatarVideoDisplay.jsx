import React, { useState } from 'react'
import { Play, Download, Loader2, AlertCircle, CheckCircle } from 'lucide-react'
import toast from 'react-hot-toast'
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001'

const AvatarVideoDisplay = ({ evaluation, formData, onClose }) => {
  const [videoId, setVideoId] = useState(null)
  const [videoPath, setVideoPath] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [progress, setProgress] = useState(0)

  const generateVideo = async () => {
    setLoading(true)
    setError(null)
    setProgress(0)
    
    try {
      toast.loading('🎬 Generating avatar video with feedback...', { id: 'video-gen' })
      
      // Call the complete pipeline: evaluate + generate video
      const response = await axios.post(
        `${API_BASE_URL}/generate-avatar-video`,
        {
          role: formData.role || 'Software Engineer',
          question: formData.question,
          answer: formData.answer
        },
        {
          onUploadProgress: (progressEvent) => {
            const percent = Math.round((progressEvent.loaded / progressEvent.total) * 100)
            setProgress(percent)
          }
        }
      )

      const { video } = response.data
      if (video && video.success) {
        setVideoId(video.video_id)
        setVideoPath(video.video_path)
        toast.success('✅ Avatar video generated!', { id: 'video-gen' })
      } else {
        setError('Failed to generate video')
        toast.error('Failed to generate video', { id: 'video-gen' })
      }
    } catch (err) {
      const errorMsg = err.response?.data?.detail || err.message || 'Video generation failed'
      setError(errorMsg)
      toast.error(`❌ ${errorMsg}`, { id: 'video-gen' })
    } finally {
      setLoading(false)
    }
  }

  const downloadVideo = async () => {
    if (!videoId) {
      toast.error('No video to download')
      return
    }

    try {
      toast.loading('📥 Downloading video...')
      const response = await axios.get(`${API_BASE_URL}/video/${videoId}`, {
        responseType: 'blob'
      })

      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `avatar_feedback_${videoId}.mp4`)
      document.body.appendChild(link)
      link.click()
      link.parentNode.removeChild(link)
      window.URL.revokeObjectURL(url)
      
      toast.success('✅ Video downloaded!')
    } catch (err) {
      toast.error('Failed to download video')
    }
  }

  const playVideo = () => {
    if (!videoId) return
    
    // Open video in new window
    window.open(`${API_BASE_URL}/video/${videoId}`, '_blank')
  }

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-lg shadow-xl max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        {/* Header */}
        <div className="sticky top-0 bg-gradient-to-r from-blue-500 to-blue-600 text-white p-6 flex justify-between items-center">
          <h2 className="text-2xl font-bold">🎬 Avatar Feedback Video</h2>
          <button
            onClick={onClose}
            className="text-white hover:bg-blue-700 rounded-full p-2 transition"
          >
            ✕
          </button>
        </div>

        <div className="p-6 space-y-6">
          {/* Evaluation Summary */}
          <div className="bg-blue-50 rounded-lg p-4 border-l-4 border-blue-500">
            <h3 className="font-semibold text-gray-900 mb-2">📊 Your Score: {evaluation.score}/10</h3>
            <p className="text-gray-700 text-sm">{evaluation.avatar_prompt}</p>
          </div>

          {/* Generate Button */}
          {!videoId && (
            <div className="space-y-4">
              {error && (
                <div className="bg-red-50 border border-red-200 rounded-lg p-4 flex gap-3">
                  <AlertCircle className="text-red-600 flex-shrink-0" size={20} />
                  <div>
                    <p className="font-semibold text-red-800">Error</p>
                    <p className="text-red-700 text-sm">{error}</p>
                  </div>
                </div>
              )}

              <button
                onClick={generateVideo}
                disabled={loading}
                className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white font-semibold py-3 px-6 rounded-lg flex items-center justify-center gap-2 transition"
              >
                {loading ? (
                  <>
                    <Loader2 size={20} className="animate-spin" />
                    Generating... {progress > 0 && `(${progress}%)`}
                  </>
                ) : (
                  <>
                    <Play size={20} />
                    Generate Avatar Video
                  </>
                )}
              </button>

              {loading && (
                <div className="w-full bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-blue-600 h-2 rounded-full transition-all"
                    style={{ width: `${progress}%` }}
                  />
                </div>
              )}

              <p className="text-gray-600 text-sm text-center">
                ⏱️ Processing time: ~10s (test) or 2-5 min with full models
              </p>
            </div>
          )}

          {/* Video Generated */}
          {videoId && (
            <div className="space-y-4">
              <div className="bg-green-50 border border-green-200 rounded-lg p-4 flex gap-3">
                <CheckCircle className="text-green-600 flex-shrink-0" size={20} />
                <div>
                  <p className="font-semibold text-green-800">Video Ready!</p>
                  <p className="text-green-700 text-sm">Your avatarbased feedback video has been generated.</p>
                </div>
              </div>

              {/* Video Preview */}
              <div className="bg-gray-900 rounded-lg overflow-hidden aspect-square">
                <video
                  src={`${API_BASE_URL}/video/${videoId}`}
                  controls
                  className="w-full h-full"
                  onError={() => toast.error('Video playback error')}
                >
                  Your browser does not support the video tag.
                </video>
              </div>

              {/* Video Info */}
              <div className="bg-gray-50 rounded-lg p-4 space-y-2">
                <div className="flex justify-between">
                  <span className="text-gray-600">Video ID:</span>
                  <code className="bg-gray-200 px-2 py-1 rounded text-sm">{videoId}</code>
                </div>
                <div className="flex justify-between">
                  <span className="text-gray-600">Status:</span>
                  <span className="text-green-600 font-semibold">✓ Ready</span>
                </div>
              </div>

              {/* Action Buttons */}
              <div className="grid grid-cols-2 gap-3">
                <button
                  onClick={playVideo}
                  className="bg-green-600 hover:bg-green-700 text-white font-semibold py-3 px-6 rounded-lg flex items-center justify-center gap-2 transition"
                >
                  <Play size={20} />
                  Play Fullscreen
                </button>

                <button
                  onClick={downloadVideo}
                  className="bg-blue-600 hover:bg-blue-700 text-white font-semibold py-3 px-6 rounded-lg flex items-center justify-center gap-2 transition"
                >
                  <Download size={20} />
                  Download
                </button>
              </div>

              {/* Regenerate Option */}
              <button
                onClick={() => {
                  setVideoId(null)
                  setVideoPath(null)
                  setProgress(0)
                }}
                className="w-full bg-gray-300 hover:bg-gray-400 text-gray-800 font-semibold py-2 px-6 rounded-lg transition"
              >
                Generate Again
              </button>
            </div>
          )}

          {/* Info Section */}
          <div className="bg-blue-50 rounded-lg p-4 space-y-2 text-sm">
            <p className="font-semibold text-gray-900">💡 How it works:</p>
            <ul className="list-disc list-inside space-y-1 text-gray-700">
              <li>AI converts your feedback to speech</li>
              <li>Avatar face animates with expressions</li>
              <li>Lip-sync is refined for realism</li>
              <li>MP4 video is generated and ready to download</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AvatarVideoDisplay
