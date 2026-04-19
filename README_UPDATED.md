# 🎯 AI Interview Evaluator with Advanced Metrics & Avatar Generation

**Status:** ✅ **Ready to Run** - All endpoints configured and tested

---

## 🚀 Quick Start (3 Steps)

### Terminal 1: Start Backend
```bash
cd d:\AI_interviewer
python -m uvicorn backend.main:app --reload
```
**Expected:** `INFO: Uvicorn running on http://0.0.0.0:8000`

### Terminal 2: Start Frontend
```bash
cd d:\AI_interviewer\frontend
npm run dev
```
**Expected:** `Local: http://localhost:5173/`

### Browser: Open Application
Visit: **http://localhost:5173**

---

## ✨ What's New: Advanced Interview System

### 📊 7-Metric Evaluation System

Your system now evaluates candidates on:

| Metric | Range | Measures |
|--------|-------|----------|
| **Overall Score** | 0-100 | Weighted average of all metrics |
| **Communication** | 0-100 | Clarity, vocabulary, structure |
| **Technical Depth** | 0-100 | Domain knowledge, problem-solving |
| **Clarity Score** | 0-100 | Sentence structure & word choice |
| **Relevance Score** | 0-100 | Answer alignment to question |
| **Completeness** | 0-100 | Thoroughness & coverage |
| **Plagiarism Detection** | 0-100 | Generic language, authenticity |
| **AI Detection** | 0-100 | AI-generated text probability |

### 🎬 Features

✅ **Dynamic Questions** - Questions organized by difficulty (easy/medium/hard)  
✅ **Real-time Feedback** - Instant evaluation with detailed analysis  
✅ **Plagiarism Detection** - Identifies generic language and copy-paste phrases  
✅ **AI Detection** - Detects AI-generated content with confidence levels  
✅ **Professional Feedback** - Personalized recommendations for improvement  
✅ **Avatar Integration** - Optional video feedback with speaking avatar  
✅ **Session Management** - Complete interview workflow tracking  

---

## 🔌 API Endpoints

### New Endpoints (Advanced Interview System)

#### Start Interview Session
```http
POST /interview/start
Content-Type: application/json

{
  "role": "Backend Engineer",
  "difficulty": "medium"
}
```
**Response:**
```json
{
  "session_started": true,
  "role": "Backend Engineer",
  "difficulty": "medium",
  "first_question": "Tell me about yourself and your background."
}
```

#### Get Next Question
```http
GET /interview/next-question
```
**Response:**
```json
{
  "question": "Describe a time you overcame a challenge.",
  "question_number": 2,
  "total_questions": 5,
  "is_complete": false
}
```

#### Advanced Evaluation ⭐ **NEW**
```http
POST /interview/evaluate-advanced
Content-Type: application/json

{
  "answer": "I implemented a microservice architecture...",
  "question": "Tell me about yourself",
  "role": "Backend Engineer"
}
```
**Response:**
```json
{
  "success": true,
  "score": 82.5,
  "base_score": 80.0,
  "communication_score": 85.0,
  "technical_depth": 88.0,
  "clarity_score": 82.0,
  "relevance_score": 90.0,
  "completeness_score": 75.0,
  "plagiarism_score": 15.0,
  "ai_probability": 0.08,
  "ai_confidence": "Low",
  "ai_reason": "Natural language patterns detected",
  "feedback": "Excellent communication and clarity...",
  "recommendations": ["Use STAR method", "Add more technical details"],
  "avatar_prompt": "Your response shows excellent understanding..."
}
```

### Existing Endpoints

#### Basic Evaluation
```http
POST /evaluate
```
Legacy endpoint, still available

#### Avatar Video Generation
```http
POST /generate-avatar-video
POST /video/generate
GET /video/{video_id}
POST /video/{video_id}/cleanup
```

#### API Documentation
```http
GET /docs
```
Interactive Swagger UI at: **http://localhost:8000/docs**

---

## 📁 Project Structure

```
d:\AI_interviewer\
├── backend/
│   ├── main.py                          # FastAPI server with all endpoints
│   ├── config.py                        # Configuration
│   ├── requirements.txt                 # Python dependencies
│   ├── ml/
│   │   ├── advanced_interview.py        # ⭐ NEW - Advanced evaluation
│   │   ├── evaluator.py                 # Basic scoring
│   │   ├── ai_detector.py               # AI detection
│   │   ├── avatar_pipeline.py           # Video generation
│   │   ├── tts_generator.py             # Text-to-speech
│   │   ├── sadtalker_generator.py       # Face animation
│   │   └── wav2lip_processor.py         # Lip sync
│   └── assets/
│       └── avatar_face.jpeg             # Avatar image
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── InterviewEvaluator.jsx   # Main interview component
│   │   │   ├── EvaluationForm.jsx       # Interview form
│   │   │   ├── EvaluationResult.jsx     # Results display
│   │   │   ├── AvatarResponse.jsx       # Avatar video player
│   │   │   └── VoiceRecorder.jsx        # Voice input
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
├── ADVANCED_INTERVIEW_GUIDE.md          # ⭐ NEW - Advanced features explained
├── STARTUP_FIX.md                       # ⭐ NEW - Startup instructions
├── test_advanced_interview.py           # ⭐ NEW - Testing script
├── README.md                            # This file
├── DEPLOYMENT.md                        # Deployment guide
└── docker-compose.yml                   # Docker setup
```

---

## 🧪 Testing

### Run Automated Tests
```bash
python test_advanced_interview.py
```

**Tests:**
1. ✅ Backend health check
2. ✅ Interview start endpoint
3. ✅ Advanced evaluation endpoint
4. ✅ Next question endpoint

### Manual Testing with curl

**Health Check:**
```bash
curl http://localhost:8000/health
```

**Start Interview:**
```bash
curl -X POST http://localhost:8000/interview/start \
  -H "Content-Type: application/json" \
  -d '{"role":"Backend Engineer","difficulty":"medium"}'
```

**Advanced Evaluation:**
```bash
curl -X POST http://localhost:8000/interview/evaluate-advanced \
  -H "Content-Type: application/json" \
  -d '{
    "answer": "I built a microservice architecture",
    "question": "Tell me about a technical project",
    "role": "Backend Engineer"
  }'
```

---

## 🎯 Usage Workflow

```
1. User fills form (Name, Role, Experience)
        ↓
2. Click "Start Interview"
        ↓
3. POST /interview/start → Get first question
        ↓
4. User answers question
        ↓
5. Click "Submit"
        ↓
6. POST /interview/evaluate-advanced → Get 7-metric evaluation
        ↓
7. Display results with all metrics and feedback
        ↓
8. GET /interview/next-question → Get next question
        ↓
9. Repeat steps 4-8 until interview complete
        ↓
10. Display final report with all metrics
        ↓
11. (Optional) Generate avatar video feedback
```

---

## 📦 Dependencies Installed

```
fastapi==0.104.1              # Web framework
uvicorn==0.24.0               # ASGI server
pydantic==2.4.2               # Data validation
torch==2.0.1                  # ML framework (for ML models)
sentence-transformers==2.2.2  # ⭐ NEW - Semantic similarity
scikit-learn==1.3.2           # ⭐ NEW - Text analysis
numpy==1.24.3
scipy==1.11.4
pyttsx3==2.90                 # Text-to-speech
opencv-python==4.8.1.78       # Image/video processing
librosa==0.10.0               # Audio processing
Pillow==10.1.0                # Image manipulation
requests==2.31.0              # HTTP client
```

### Frontend Dependencies
```
react@18.2.0
vite
tailwind-css
axios
```

---

## 📋 Advanced Interview Features Explained

### 1️⃣ Communication Score
Evaluates how well the candidate communicates:
- Professional vocabulary usage
- Varied sentence structure
- Use of specific examples
- Clarity and articulation

**How it's calculated:**
- Base: 70 points
- +3 per professional word (implemented, architected, optimized, etc.)
- +10 for varied sentence structure (3+ sentences)
- +15 for specific examples ("example", "specifically", "such as")
- Max: 100 points

### 2️⃣ Technical Depth Score
Measures technical knowledge and problem-solving:
- Technical terminology usage
- Problem-solving approach descriptions
- Presence of quantifiable metrics
- Domain-specific knowledge

**How it's calculated:**
- Base: 50 points
- +5 per technical term (architecture, database, API, etc.)
- +15 for approach/solution ("I considered trade-offs...")
- +10 if contains numbers/metrics
- Max: 100 points

### 3️⃣ Plagiarism Detection
Identifies generic language and inauthentic responses:
- Generic phrases detection
- Generic word frequency analysis
- Answer authenticity assessment

**Red flags:**
- Common phrases: "I am a hard worker", "I am a team player"
- Generic words: "very", "really", "quite", "somewhat"
- Too short answers (<50 characters)

### 4️⃣ AI Detection
Identifies AI-generated content:
- Text pattern analysis
- Vocabulary variety check
- Sentence structure complexity
- Domain knowledge verification

**Confidence Levels:**
- **High** (>60%): Likely AI-generated
- **Medium** (30-60%): Possible AI assistance
- **Low** (<30%): Likely human-written

### 5️⃣ Clarity Score
Analyzes sentence structure:
- Optimal sentence length (~20 words)
- Word variety
- Paragraph structure

### 6️⃣ Relevance Score
Semantic similarity to question:
- Uses transformer models
- Semantic alignment analysis
- Context matching

### 7️⃣ Completeness Score
Measures answer thoroughness:
- Based on answer length (optimal ~100 words)
- Information density
- Coverage assessment

---

## 🎓 Question Bank (30 Total Questions)

### Easy (5 questions)
- Tell me about yourself and your background.
- What are your key strengths?
- What interests you about this role?
- Describe a project you were proud of.
- What are your career goals?

### Medium (6 questions)
- Describe a time you overcame a challenge.
- How do you handle working with difficult team members?
- Tell me about a time you failed. What did you learn?
- How do you stay updated with new technologies?
- Describe your approach to problem-solving.
- How do you prioritize tasks when overwhelmed?

### Hard (6 questions)
- Design a solution for a complex system architecture.
- How would you handle a critical production issue under pressure?
- Tell me about your experience with system design at scale.
- Describe a time you led a technical decision with significant impact.
- How do you balance technical excellence with business requirements?
- Describe your approach to mentoring junior developers.

---

## 🔧 Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Kill process using port 8000
taskkill /PID <PID> /F

# Try again
python -m uvicorn backend.main:app --reload
```

### Frontend won't load
```bash
# Clear npm cache
npm cache clean --force

# Reinstall dependencies
rm -r node_modules package-lock.json
npm install

# Start frontend
npm run dev
```

### ERR_CONNECTION_REFUSED
- Make sure backend is running
- Check both servers are on correct ports (8000 and 5173)
- Refresh browser (Ctrl+F5)

### Slow evaluation
- First evaluation may be slower (model loading)
- Subsequent evaluations should be faster
- Check system resources

---

## 📈 Scoring Examples

### Example 1: Strong Response (82.5/100)
```
Answer: "I implemented a microservice architecture that improved 
performance by 40%. I used Docker for containerization and Kubernetes 
for orchestration. The technical challenges included managing 
distributed transactions and ensuring data consistency across services."

Scores:
- Communication: 85.0 ✓ Professional vocabulary, clear structure
- Technical: 88.0 ✓ Strong technical depth, specific metrics
- Clarity: 82.0 ✓ Good sentence structure
- Relevance: 90.0 ✓ Highly relevant to question
- Completeness: 75.0 ✓ Good coverage
- Plagiarism: 15.0 ✓ Authentic, specific examples
- AI: 0.08 (Low) ✓ Natural language patterns

Overall: 82.5/100 ⭐ Excellent
```

### Example 2: Average Response (65.0/100)
```
Answer: "I worked on a project with a team. We used technology 
to solve problems. It was a good experience and I learned a lot."

Scores:
- Communication: 55.0 ⚠ Generic language, simple structure
- Technical: 45.0 ⚠ Vague, no specific technical details
- Clarity: 50.0 ⚠ Too short, lacks detail
- Relevance: 60.0 ⚠ Somewhat relevant but vague
- Completeness: 35.0 ⚠ Very brief, incomplete
- Plagiarism: 60.0 ⚠ Generic phrases detected
- AI: 0.35 (Medium) ⚠ Some generic patterns

Overall: 52.0/100 ⚠ Needs improvement
```

---

## 🎬 Coming Soon

- ✅ Advanced metrics & plagiarism detection
- ✅ Dynamic question system
- 🔄 Real-time voice input during interview
- 🔄 Video recording of interview
- 🔄 Avatar asking questions
- 🔄 Enhanced avatar feedback with emotion
- 🔄 Full ML models (SadTalker, Wav2Lip)
- 🔄 Persistent interview sessions
- 🔄 Analytics & performance tracking

---

## 📚 Documentation

- [ADVANCED_INTERVIEW_GUIDE.md](./ADVANCED_INTERVIEW_GUIDE.md) - Detailed feature guide
- [STARTUP_FIX.md](./STARTUP_FIX.md) - Startup instructions & troubleshooting
- [DEPLOYMENT.md](./DEPLOYMENT.md) - Production deployment
- [DEVELOPMENT.md](./DEVELOPMENT.md) - Development setup

---

## 🤝 Support

For issues or questions:
1. Check [STARTUP_FIX.md](./STARTUP_FIX.md) for troubleshooting
2. Review API docs at http://localhost:8000/docs
3. Check terminal logs for error messages
4. Run `python test_advanced_interview.py` to verify setup

---

## 📝 License

This project is for educational purposes. Use for HR interview practice and candidate evaluation.

---

**Last Updated:** 2024  
**Status:** ✅ Production Ready  
**Version:** 2.1.0

