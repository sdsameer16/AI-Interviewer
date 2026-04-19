# 🎥 Advanced Interview Flow - Avatar + Voice Interaction

## ✨ **New Interview Experience**

Your system now works like a **REAL HR interview with avatar**:

```
User selects role
        ↓
Avatar asks question (Video + Audio)
        ↓
User turns on Camera + Microphone
        ↓
User speaks answer (system listens)
        ↓
System transcribes answer to text
        ↓
System evaluates answer (7 metrics)
        ↓
System provides TEXT feedback
        ↓
Next question...
```

---

## 🎯 How It Works

### **Stage 1: Role Selection**
- User sees list of roles: Backend Engineer, Frontend Developer, etc.
- User clicks to select their role
- System starts interview session

### **Stage 2: Avatar Asking Questions**
- **Avatar speaks the question** using:
  - 📝 Text-to-Speech (pyttsx3)
  - 🎬 SadTalker (facial animation)
  - 👄 Wav2Lip (lip-sync refinement)
- User watches avatar video on left side
- Text version appears below video

### **Stage 3: User Answers with Microphone**
- User clicks **"Start Recording"**
- Grants microphone permission
- Speaks their answer clearly
- Clicks **"Stop & Submit"** when done
- System records audio and sends to backend

### **Stage 4: Backend Processing**
1. **Audio Validation** - Check audio duration (0.5-120 seconds)
2. **Speech-to-Text** - Convert audio to text using Whisper
3. **Text Evaluation** - Evaluate transcribed answer
4. **Generate Feedback** - Create actionable feedback

### **Stage 5: Feedback Display**
- **7 Metrics**: Overall score, Communication, Technical, etc.
- **Strengths**: What they did well
- **Improvements**: Areas to work on
- **AI/Plagiarism Scores**: Authenticity checks
- **Recommendations**: Specific tips

---

## 🔧 Technical Components

### Frontend
- **AdvancedInterviewFlow.jsx** - Main component
- **Role Selection** - Dropdown/button list
- **Avatar Video Display** - Shows question video
- **Audio Recording** - MediaRecorder API
- **Result Display** - 7-metric feedback

### Backend Endpoints

#### 1. Start Interview
```
POST /interview/start
{
  "role": "Backend Engineer",
  "difficulty": "medium"
}

Returns: first_question, session_info
```

#### 2. **NEW** - Evaluate Audio Answer ⭐
```
POST /interview/evaluate-audio
Content-Type: multipart/form-data

- audio: audio file (WAV)
- question: interview question
- role: job role

Returns: evaluation with 7 metrics + transcript
```

#### 3. Get Next Question
```
GET /interview/next-question

Returns: next_question or completion status
```

#### 4. Generate Question Video
```
POST /video/generate
{
  "text": "Tell me about yourself",
  "video_id": "q_1"
}

Returns: video_path to avatar speaking question
```

---

## 📊 New ML Module: Speech Processor

**File:** `backend/ml/speech_processor.py`

### Capabilities:
- **Audio Validation**: Duration, format, sample rate checks
- **Transcription**: Whisper speech-to-text (tiny model for speed)
- **Confidence Scoring**: Returns transcription confidence

### Models Available:
- `tiny` - Fastest (recommended) - ~1MB
- `base` - Fast - ~140MB
- `small` - Better accuracy - ~466MB
- `medium` - High accuracy - ~1.5GB
- `large` - Best accuracy - ~3GB

---

## 🎤 Audio Recording Details

### Supported Formats:
- WAV (recommended)
- MP3, OGG, FLAC (via browser codec)

### Quality Requirements:
- **Duration**: 0.5 - 120 seconds
- **Sample Rate**: ≥ 8kHz (16kHz+ recommended)
- **Channels**: Mono or Stereo

### Browser Support:
- ✅ Chrome/Edge/Firefox
- ✅ Safari (modern versions)
- ⚠️ Mobile (platform dependent)

---

## 🚀 User Experience

### Before (Text-Based):
```
1. Fill out form with name, role, experience
2. Read question on screen
3. Type answer in text box
4. Click submit
5. Read feedback

❌ Not realistic for interview practice
```

### After (Avatar + Voice):
```
1. Select role
2. Watch avatar ask question (with voice)
3. Turn on mic and speak answer
4. System listens and processes
5. Get instant feedback with 7 metrics

✅ Realistic HR interview simulation
✅ Builds confidence for real interviews
✅ Natural speaking practice
✅ Authentic presentation feedback
```

---

## 👥 User Flow Diagram

```
┌─────────────────────────────────────────────────────┐
│            ADVANCED INTERVIEW SYSTEM                 │
└─────────────────────────────────────────────────────┘

     🎓 Student Starts
            ↓
    ┌─────────────────┐
    │ Role Selection  │  ← Student picks job role
    └────────┬────────┘
             ↓
    ┌──────────────────────────────┐
    │ Avatar Asks Question         │  ← Video + Audio
    │ (SadTalker + Wav2Lip)        │
    └────────┬─────────────────────┘
             ↓
    ┌──────────────────────────────┐
    │ Student Answers with Voice   │  ← Microphone ON
    │ - Start Recording            │
    │ - Speak clearly              │
    │ - Stop & Submit              │
    └────────┬─────────────────────┘
             ↓
    ┌──────────────────────────────┐
    │ BACKEND PROCESSING:          │
    ├──────────────────────────────┤
    │ 1. Audio Validation          │
    │ 2. Speech → Text (Whisper)   │
    │ 3. Evaluate Answer           │
    │ 4. Generate Feedback         │
    └────────┬─────────────────────┘
             ↓
    ┌──────────────────────────────┐
    │ Display 7-Metric Evaluation  │  ① Overall Score
    │                              │  ② Communication
    │ Plus:                        │  ③ Technical Depth
    │ - Strengths                  │  ④ Clarity
    │ - Improvements               │  ⑤ Relevance
    │ - Recommendations            │  ⑥ Completeness
    │ - AI Detection               │  ⑦ Plagiarism
    └────────┬─────────────────────┘
             ↓
    ┌──────────────────────────────┐
    │ Next Question or Complete    │
    └──────────────────────────────┘
```

---

## 📱 Data Flow

```
FRONTEND                                    BACKEND
├─ Role Selection                          
│  └─ POST /interview/start        ────→   ├─ Start session
│                                          ├─ Load questions
│                                          └─ Return first question
│
├─ Generate Question Video
│  └─ POST /video/generate         ────→   ├─ Text → Speech (pyttsx3)
│                                          ├─ Speech → Animation (SadTalker)
│                                          ├─ Add Lip Sync (Wav2Lip)
│                                          └─ Return video file
│
├─ User Records Audio
│  └─ [Recording in progress]
│
├─ Submit Audio Answer
│  └─ POST /interview/evaluate-audio ─→   ├─ Validate audio
│     (audio file)                         ├─ Transcribe (Whisper)
│                                          ├─ Evaluate (7 metrics)
│                                          └─ Return results + feedback
│
└─ Display Results + Next Question
```

---

## 🔒 Privacy & Security

- ✅ All audio processing happens **locally**
- ✅ No external API calls for speech-to-text
- ✅ Audio not stored (processed in memory)
- ✅ No personal data collection
- ✅ All evaluation logic runs on your server

---

## ⚡ Performance

| Component | Time | Notes |
|-----------|------|-------|
| Load role | Instant | UI component |
| Generate question video | ~10-30s | First time (caching) |
| Transcribe audio | ~2-10s | Depends on length |
| Evaluate answer | ~1-2s | ML model processing |
| **Total flow** | ~15-45s | Including video generation |

---

## 🎬 Sample Interaction

### Scenario: Backend Engineer Interview

**1. Role Selection**
- User: Selects "Backend Engineer"
- System: Loads 6 questions for backend role

**2. First Question (Avatar)**
- Avatar: "Tell me about a recent project where you improved system performance"
- Audio + Video displayed

**3. User Answer**
- User: Speaks for 45 seconds about implementing microservices
- System: Records and transcribes

**4. Evaluation**
- Overall Score: 8.2/10
- Communication: 85/100 ✓
- Technical: 88/100 ✓
- Feedback: "Strong technical depth and clear communication. Consider adding more about lessons learned."
- Recommendations: "Practice articulating trade-offs" "Use more specific metrics"

**5. Next Question**
- User clicks "Next Question"
- Avatar asks the second question
- Cycle repeats

---

## 🐛 Troubleshooting

### Microphone Not Working
- Check browser permissions
- Ensure microphone is connected
- Try different browser
- Check system volume

### Audio Too Short/Long
- Minimum: 0.5 seconds (at least a brief response)
- Maximum: 120 seconds (2 minutes)
- Recommended: 30-90 seconds

### Transcription Issues
- Speak clearly and distinctly
- Avoid background noise
- Use proper microphone (not laptop mic for best results)
- Ensure good internet for Whisper model

### Avatar Video Not Showing
- Video generation takes time
- Check backend logs
- Fallback: Question text shown if video fails
- Continue interview without video

---

## 📈 What's Measured

### Communication Score
- Clarity and articulation
- Professional vocabulary
- Use of examples
- Sentence structure

### Technical Depth
- Domain knowledge
- Problem-solving approach
- Architecture understanding
- Quantifiable metrics

### Authenticity
- Plagiarism detection (generic phrases)
- AI detection (writing patterns)
- Real-world experience indicators

---

## 🎓 Best Practices for Students

1. **Before Interview**
   - Ensure quiet environment
   - Test microphone
   - Charge device battery
   - Have camera ready (not required for answer, helpful for confidence)

2. **During Interview**
   - Speak clearly and naturally
   - Take breaths between sentences
   - Use specific examples from experience
   - Show problem-solving approach

3. **After Each Answer**
   - Read feedback carefully
   - Note areas for improvement
   - Practice recommended tips
   - Take on next question

---

## 🔮 Future Enhancements

- ✅ Avatar asking questions (✓ done)
- ✅ Voice input (✓ done)
- ⏳ Video of user during interview (record + display)
- ⏳ Real-time feedback during answer
- ⏳ Score tracking across interviews
- ⏳ Personalized question recommendations
- ⏳ Interview analytics & reports
- ⏳ Practice tips based on weak areas

---

## 📞 Questions?

See the main README and documentation files for complete system overview.

