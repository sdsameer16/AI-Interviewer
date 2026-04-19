import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import RealtimeAvatar from './RealtimeAvatar';

const API_HOST = import.meta.env.VITE_API_HOST || 'http://localhost';
const API_PORT = import.meta.env.VITE_API_PORT || '8001';
const API_URL = `${API_HOST}:${API_PORT}`;

export default function AdvancedInterviewFlow() {
  // State
  const [stage, setStage] = useState('roleSelection'); // roleSelection, interviewing, feedback
  const [selectedRole, setSelectedRole] = useState('');
  const [currentQuestion, setCurrentQuestion] = useState('');
  const [questionVideo, setQuestionVideo] = useState(null);
  const [questionAudio, setQuestionAudio] = useState(null);
  const [isRecording, setIsRecording] = useState(false);
  const [recordingTime, setRecordingTime] = useState(0);
  const [feedback, setFeedback] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [questionCount, setQuestionCount] = useState(0);
  const [avatarSpeech, setAvatarSpeech] = useState('');
  const [isAvatarSpeaking, setIsAvatarSpeaking] = useState(false);
  const [, setTranscript] = useState('');

  // Refs
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);
  const audioMimeTypeRef = useRef('audio/wav');
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const recordingTimerRef = useRef(null);

  const roles = ['Backend Engineer', 'Frontend Developer', 'Full Stack Developer', 'Data Scientist', 'DevOps Engineer'];

  // Start interview with selected role
  const handleStartInterview = async () => {
    if (!selectedRole) {
      setError('Please select a role');
      return;
    }

    setLoading(true);
    setError('');
    try {
      // Start interview session
      const response = await axios.post(`${API_URL}/interview/start`, {
        role: selectedRole,
        difficulty: 'medium'
      });

      setCurrentQuestion(response.data.first_question);
      setQuestionCount(1);
      setStage('interviewing');
      setFeedback(null);

      // Generate avatar video for this question (non-blocking)
      generateQuestionVideo(response.data.first_question);
    } catch (err) {
      setError(`Failed to start interview: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Generate avatar video speaking the question using real-time avatar
  const generateQuestionVideo = async (question) => {
    try {
      // Extract question text if it's an object
      const questionText = typeof question === 'string' ? question : (question?.question || question?.text || '');
      
      console.log('🎭 Setting up real-time avatar for question:', questionText);
      
      // Set the text for RealtimeAvatar component - it will handle WebSocket and animation
      setAvatarSpeech(questionText);
      
      // Keep the legacy audio as backup/fallback
      try {
        const ttsResponse = await axios.post(`${API_URL}/interview/speak-question`, {
          text: questionText,
          video_id: `q_${questionCount}`
        });

        if (ttsResponse.data.download_url) {
          const audioUrl = `${API_URL}${ttsResponse.data.download_url}`;
          const audio = new Audio(audioUrl);
          setQuestionAudio(audio);
          console.log('✅ Backup audio ready:', audioUrl);
        }
      } catch (ttsErr) {
        console.warn('⚠️ Could not generate backup audio:', ttsErr.message);
      }
      
      // Still generate video in background for quality (optional)
      try {
        console.log('📹 Requesting background video generation (for replay)...');
        const videoResponse = await axios.post(`${API_URL}/video/generate`, {
          text: questionText,
          video_id: `q_${questionCount}_video`
        });

        if (videoResponse.data.success && videoResponse.data.video_path) {
          const videoUrl = videoResponse.data.video_path.startsWith('http') 
            ? videoResponse.data.video_path 
            : `${API_URL}${videoResponse.data.video_path}`;
          
          setQuestionVideo(videoUrl);
          console.log('✅ Background video ready for replay:', videoUrl);
        }
      } catch (videoErr) {
        console.warn('⚠️ Could not generate background video:', videoErr.message);
        setQuestionVideo(null);
      }
    } catch (err) {
      console.error('❌ Question generation error:', err.message);
    }
  };

  // Start recording user answer
  const handleStartRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ 
        audio: true,
        video: false 
      });

      audioChunksRef.current = [];
      
      // Detect supported MIME type - prefer WAV, fallback to WebM
      let mimeType = 'audio/wav';
      if (!MediaRecorder.isTypeSupported('audio/wav')) {
        mimeType = MediaRecorder.isTypeSupported('audio/webm') ? 'audio/webm' : '';
      }
      audioMimeTypeRef.current = mimeType;
      console.log('🎤 Recording audio format:', mimeType);
      
      const mediaRecorder = new MediaRecorder(stream, { mimeType: mimeType || undefined });
      
      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorder.onstop = async () => {
        // Audio recording finished
        stream.getTracks().forEach(track => track.stop());
      };

      mediaRecorderRef.current = mediaRecorder;
      mediaRecorder.start();
      setIsRecording(true);
      setRecordingTime(0);

      // Timer
      recordingTimerRef.current = setInterval(() => {
        setRecordingTime(prev => {
          if (prev >= 120) { // 2 minute max
            stopRecording();
            return 120;
          }
          return prev + 1;
        });
      }, 1000);
    } catch (err) {
      setError(`Microphone access denied: ${err.message}`);
    }
  };

  // Stop recording and submit
  const stopRecording = async () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      clearInterval(recordingTimerRef.current);
      
      // Wait for ondataavailable to finish
      setTimeout(() => {
        submitAudio();
      }, 500);
    }
  };

  // Submit audio for evaluation
  const submitAudio = async () => {
    try {
      setLoading(true);
      setError('');

      // Convert audio chunks to blob using the actual recorded format
      const mimeType = audioMimeTypeRef.current || 'audio/wav';
      const audioBlob = new Blob(audioChunksRef.current, { type: mimeType });

      // Create form data
      const formData = new FormData();
      formData.append('audio', audioBlob, 'answer.wav');
      // Extract question text - handle both string and object formats
      const questionText = typeof currentQuestion === 'string' ? currentQuestion : (currentQuestion?.question || currentQuestion?.text || '');
      formData.append('question', questionText);
      formData.append('role', selectedRole);

      console.log('📤 Submitting audio evaluation:', { 
        questionText, 
        role: selectedRole, 
        audioSize: audioBlob.size 
      });

      // Send to backend
      const response = await axios.post(`${API_URL}/interview/evaluate-audio`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      });

      console.log('✅ Evaluation response:', response.data);

      // Show feedback
      setFeedback(response.data);
      setStage('feedback');
      setTranscript(response.data.transcript || '');
    } catch (err) {
      console.error('❌ Evaluation error:', err.response?.data || err.message);
      setError(`Evaluation failed: ${err.response?.data?.detail || err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Go to next question
  const handleNextQuestion = async () => {
    try {
      setLoading(true);
      const response = await axios.get(`${API_URL}/interview/next-question`);

      if (response.data.is_complete) {
        setStage('complete');
      } else {
        setCurrentQuestion(response.data.question);
        setQuestionCount(response.data.question_number);
        setFeedback(null);
        setStage('interviewing');
        // Generate avatar video (non-blocking - don't await)
        generateQuestionVideo(response.data.question);
      }
    } catch (err) {
      setError(`Failed to get next question: ${err.message}`);
    } finally {
      setLoading(false);
    }
  };

  // Restart interview
  const handleRestart = () => {
    setStage('roleSelection');
    setSelectedRole('');
    setCurrentQuestion('');
    setQuestionVideo(null);
    setFeedback(null);
    setQuestionCount(0);
  };

  // Format time
  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-purple-900 to-gray-900 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-white mb-2">🎓 AI Interview Practice</h1>
          <p className="text-gray-300">Real-time avatar-based interview with voice interaction</p>
        </div>

        {/* Error Display */}
        {error && (
          <div className="bg-red-500 bg-opacity-20 border border-red-500 text-red-200 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        {/* Stage 1: Role Selection */}
        {stage === 'roleSelection' && (
          <div className="bg-gray-800 bg-opacity-50 backdrop-blur-sm rounded-2xl p-8 max-w-2xl mx-auto">
            <h2 className="text-2xl font-bold text-white mb-6">Select Your Role</h2>
            <div className="grid grid-cols-1 gap-3 mb-8">
              {roles.map((role) => (
                <button
                  key={role}
                  onClick={() => setSelectedRole(role)}
                  className={`p-4 rounded-lg font-semibold transition ${
                    selectedRole === role
                      ? 'bg-blue-600 text-white'
                      : 'bg-gray-700 text-gray-200 hover:bg-gray-600'
                  }`}
                >
                  {role}
                </button>
              ))}
            </div>

            <button
              onClick={handleStartInterview}
              disabled={!selectedRole || loading}
              className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-bold py-3 rounded-lg transition"
            >
              {loading ? 'Starting...' : 'Start Interview'}
            </button>
          </div>
        )}

        {/* Stage 2: Interview (Asking Question + Recording Answer) */}
        {stage === 'interviewing' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Left: Avatar Video */}
            <div className="bg-gray-800 bg-opacity-50 backdrop-blur-sm rounded-2xl p-6">
              <div className="mb-4">
                <h3 className="text-lg font-semibold text-white mb-2">
                  Question {questionCount}
                </h3>
              </div>

              {/* Real-time Avatar with WebSocket lip-sync */}
              <div className="w-full bg-gradient-to-br from-purple-900 to-indigo-900 rounded-lg mb-4 p-6">
                <RealtimeAvatar 
                  text={avatarSpeech}
                  autoPlay={true}
                  onSpeechStart={() => setIsAvatarSpeaking(true)}
                  onSpeechEnd={() => setIsAvatarSpeaking(false)}
                  className="mx-auto"
                />
                
                {/* Fallback video if available */}
                {questionVideo && !isAvatarSpeaking && (
                  <div className="mt-4">
                    <video
                      key={questionVideo}
                      src={questionVideo}
                      controls
                      className="w-full max-h-48 object-contain bg-black rounded-lg"
                      onError={(e) => {
                        console.error('❌ Video playback error:', e);
                        setQuestionVideo(null);
                      }}
                    />
                    <p className="text-gray-400 text-xs text-center mt-2">HD version for replay</p>
                  </div>
                )}
              </div>

              <div className="text-gray-300 text-sm mb-4">
                <strong>Question:</strong> {currentQuestion}
              </div>

              {/* Replay Buttons */}
              <div className="flex gap-2">
                <button
                  onClick={() => {
                    // Re-trigger RealtimeAvatar by temporarily clearing and resetting text
                    const currentText = avatarSpeech;
                    setAvatarSpeech('');
                    setTimeout(() => setAvatarSpeech(currentText), 100);
                  }}
                  disabled={!avatarSpeech || isAvatarSpeaking}
                  className="flex-1 bg-purple-600 hover:bg-purple-700 disabled:bg-gray-600 text-white font-bold py-2 px-4 rounded-lg transition flex items-center justify-center gap-2"
                >
                  🎭 Replay with Avatar
                </button>
                <button
                  onClick={() => {
                    if (questionAudio) {
                      questionAudio.currentTime = 0;
                      questionAudio.play().catch(err => console.warn('Audio playback error:', err));
                    }
                  }}
                  className="flex-1 bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded-lg transition flex items-center justify-center gap-2"
                >
                  🔊 Audio Only
                </button>
              </div>
            </div>

            {/* Right: Recording Interface */}
            <div className="bg-gray-800 bg-opacity-50 backdrop-blur-sm rounded-2xl p-6">
              <h3 className="text-lg font-semibold text-white mb-6">Your Answer</h3>

              {/* Recording Status */}
              <div className="bg-gray-700 rounded-lg p-4 mb-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-gray-300 text-sm mb-1">Recording Status</p>
                    <p className={`text-2xl font-bold ${isRecording ? 'text-red-400' : 'text-gray-400'}`}>
                      {isRecording ? '🔴 Recording...' : '⭕ Not Recording'}
                    </p>
                  </div>
                  <div className="text-3xl font-mono text-white">
                    {formatTime(recordingTime)}
                  </div>
                </div>
              </div>

              {/* Instructions */}
              <div className="bg-blue-900 bg-opacity-30 border border-blue-500 rounded-lg p-4 mb-6">
                <p className="text-blue-100 text-sm">
                  <strong>📝 Instructions:</strong>
                  <br />
                  1. Click "Start Recording"
                  <br />
                  2. Grant microphone permission
                  <br />
                  3. Speak your answer clearly
                  <br />
                  4. Click "Stop & Submit" when done
                </p>
              </div>

              {/* Buttons */}
              <div className="flex gap-3">
                {!isRecording ? (
                  <button
                    onClick={handleStartRecording}
                    disabled={loading}
                    className="flex-1 bg-green-600 hover:bg-green-700 disabled:bg-gray-600 text-white font-bold py-3 rounded-lg transition"
                  >
                    🎤 Start Recording
                  </button>
                ) : (
                  <button
                    onClick={stopRecording}
                    className="flex-1 bg-red-600 hover:bg-red-700 text-white font-bold py-3 rounded-lg transition"
                  >
                    ⏹️ Stop & Submit
                  </button>
                )}
              </div>

              {loading && (
                <div className="mt-4 p-4 bg-yellow-900 bg-opacity-30 border border-yellow-600 rounded-lg">
                  <p className="text-yellow-200">⏳ Processing your answer...</p>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Stage 3: Feedback */}
        {stage === 'feedback' && feedback && (
          <div className="bg-gray-800 bg-opacity-50 backdrop-blur-sm rounded-2xl p-8 max-w-4xl mx-auto">
            <h2 className="text-3xl font-bold text-white mb-6">📊 Evaluation Results</h2>

            {/* Score */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
              <div className="bg-blue-900 bg-opacity-50 rounded-lg p-4">
                <p className="text-gray-300 text-sm mb-2">Overall Score</p>
                <p className="text-4xl font-bold text-blue-400">{feedback.score?.toFixed(1)}/10</p>
              </div>
              
              <div className="bg-green-900 bg-opacity-50 rounded-lg p-4">
                <p className="text-gray-300 text-sm mb-2">Communication</p>
                <p className="text-4xl font-bold text-green-400">
                  {(feedback.communication_score / 10)?.toFixed(1)}/10
                </p>
              </div>
              
              <div className="bg-purple-900 bg-opacity-50 rounded-lg p-4">
                <p className="text-gray-300 text-sm mb-2">Technical Depth</p>
                <p className="text-4xl font-bold text-purple-400">
                  {(feedback.technical_depth / 10)?.toFixed(1)}/10
                </p>
              </div>
            </div>

            {/* Strengths & Weakness */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
              <div className="bg-green-900 bg-opacity-20 border border-green-600 rounded-lg p-4">
                <p className="text-green-400 font-bold mb-2">✅ Strengths</p>
                <p className="text-gray-200">{feedback.strengths}</p>
              </div>

              <div className="bg-yellow-900 bg-opacity-20 border border-yellow-600 rounded-lg p-4">
                <p className="text-yellow-400 font-bold mb-2">⚠️ Areas to Improve</p>
                <p className="text-gray-200">{feedback.weakness}</p>
              </div>
            </div>

            {/* Plagiarism & AI Detection */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8">
              <div className="bg-red-900 bg-opacity-20 border border-red-600 rounded-lg p-4">
                <p className="text-red-400 font-bold mb-2">🔍 Plagiarism Detection</p>
                <p className="text-gray-200">{feedback.plagiarism_score?.toFixed(1)}% Risk</p>
              </div>

              <div className="bg-orange-900 bg-opacity-20 border border-orange-600 rounded-lg p-4">
                <p className="text-orange-400 font-bold mb-2">🤖 AI Detection</p>
                <p className="text-gray-200">{feedback.ai_confidence} ({(feedback.ai_probability * 100)?.toFixed(1)}%)</p>
              </div>
            </div>

            {/* Detailed Feedback */}
            <div className="bg-gray-700 rounded-lg p-6 mb-8">
              <p className="text-white font-bold mb-3">💬 Detailed Feedback</p>
              <p className="text-gray-200 leading-relaxed">{feedback.feedback}</p>
            </div>

            {/* Recommendations */}
            <div className="bg-blue-900 bg-opacity-20 border border-blue-600 rounded-lg p-6 mb-8">
              <p className="text-blue-400 font-bold mb-3">📈 Recommendations</p>
              <ul className="space-y-2">
                {feedback.recommendations?.map((rec, idx) => (
                  <li key={idx} className="text-gray-200">
                    • {rec}
                  </li>
                ))}
              </ul>
            </div>

            {/* Buttons */}
            <div className="flex gap-4">
              <button
                onClick={handleNextQuestion}
                disabled={loading}
                className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white font-bold py-3 rounded-lg transition"
              >
                {loading ? 'Loading...' : '▶️ Next Question'}
              </button>
              
              <button
                onClick={handleRestart}
                className="flex-1 bg-gray-600 hover:bg-gray-700 text-white font-bold py-3 rounded-lg transition"
              >
                🔄 New Interview
              </button>
            </div>
          </div>
        )}

        {/* Stage 4: Interview Complete */}
        {stage === 'complete' && (
          <div className="bg-gray-800 bg-opacity-50 backdrop-blur-sm rounded-2xl p-8 max-w-2xl mx-auto text-center">
            <h2 className="text-3xl font-bold text-white mb-4">🎉 Interview Complete!</h2>
            <p className="text-gray-300 mb-8">
              Thank you for practicing with our AI interview system. You've answered {questionCount} questions.
            </p>

            <button
              onClick={handleRestart}
              className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-8 rounded-lg transition"
            >
              Start New Interview
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
