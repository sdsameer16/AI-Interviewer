import React, { useState, useRef } from 'react'
import toast from 'react-hot-toast'
import { Mic, Square, Send } from 'lucide-react'

const VoiceRecorder = ({ onTranscript, placeholder = 'Speak your answer...' }) => {
  const [isRecording, setIsRecording] = useState(false)
  const [audioURL, setAudioURL] = useState(null)
  const [transcript, setTranscript] = useState('')
  const mediaRecorderRef = useRef(null)
  const audioChunksRef = useRef([])

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      const mediaRecorder = new MediaRecorder(stream)
      
      mediaRecorder.onstart = () => {
        audioChunksRef.current = []
        setIsRecording(true)
      }

      mediaRecorder.ondataavailable = (e) => {
        audioChunksRef.current.push(e.data)
      }

      mediaRecorder.onstop = async () => {
        const audio = new Blob(audioChunksRef.current, { type: 'audio/wav' })
        const url = URL.createObjectURL(audio)
        setAudioURL(url)
        setIsRecording(false)
        
        // Mock transcription - in production, use Web Speech API or backend service
        await mockTranscription()
      }

      mediaRecorderRef.current = mediaRecorder
      mediaRecorder.start()
    } catch (error) {
      toast.error('Microphone access denied')
    }
  }

  const stopRecording = () => {
    if (mediaRecorderRef.current) {
      mediaRecorderRef.current.stop()
    }
  }

  const mockTranscription = async () => {
    // In production, use:
    // - Web Speech API for browser-based transcription
    // - Or send audio to backend for transcription using Whisper API
    toast.loading('Transcribing audio...')
    
    // Simulate API call
    setTimeout(() => {
      const mockResult = 'I would implement a caching strategy using Redis...'
      setTranscript(mockResult)
      toast.dismiss()
      toast.success('Transcription complete')
    }, 2000)
  }

  const handleSendTranscript = () => {
    if (transcript.trim()) {
      onTranscript(transcript)
      toast.success('Answer added from voice')
      // Reset
      setTranscript('')
      setAudioURL(null)
    }
  }

  return (
    <div className="space-y-4">
      <div className="flex gap-4 items-center">
        {!isRecording ? (
          <button
            onClick={startRecording}
            className="flex items-center gap-2 bg-red-500 hover:bg-red-600 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            <Mic size={20} />
            Start Recording
          </button>
        ) : (
          <button
            onClick={stopRecording}
            className="flex items-center gap-2 bg-gray-600 hover:bg-gray-700 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            <Square size={20} />
            Stop Recording
          </button>
        )}
        
        {isRecording && (
          <div className="flex items-center gap-2 text-red-600">
            <div className="w-3 h-3 bg-red-600 rounded-full animate-pulse"></div>
            <span className="font-medium">Recording...</span>
          </div>
        )}
      </div>

      {audioURL && (
        <div className="bg-gray-50 p-4 rounded-lg">
          <p className="text-sm font-medium text-gray-700 mb-2">Recorded Audio</p>
          <audio src={audioURL} controls className="w-full mb-4" />
        </div>
      )}

      {transcript && (
        <div className="bg-blue-50 p-4 rounded-lg">
          <p className="text-sm font-medium text-gray-700 mb-2">Transcript</p>
          <p className="text-gray-800 mb-4">{transcript}</p>
          <button
            onClick={handleSendTranscript}
            className="flex items-center gap-2 bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 px-4 rounded-lg transition"
          >
            <Send size={18} />
            Use This Answer
          </button>
        </div>
      )}
    </div>
  )
}

export default VoiceRecorder
