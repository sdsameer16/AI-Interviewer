# � AI Interview Evaluator with Avatar Video Generation

An intelligent system for evaluating technical interview answers with AI-generated avatar feedback videos. Get instant ML-based scoring with personalized video responses delivered by an animated avatar.
**👉 [NEW] See the [Frontend + Backend Integration Guide](FRONTEND_BACKEND_INTEGRATION.md) for complete setup!**

## ⚡ Quick Start

```bash
# 1. Verify setup
python verify_setup.py

# 2. Start backend (Terminal 1)
cd backend && python -m uvicorn backend.main:app --reload

# 3. Start frontend (Terminal 2)
cd frontend && npm run dev

# 4. Open browser
http://localhost:5173
```

## 🎯 3 Ways to View Video Output

### 1️⃣ **Frontend UI** (Recommended) - `http://localhost:5173`
- 🎨 Beautiful React interface
- 📝 Fill interview form
- 🎬 Generate and play videos in modal
- 💾 Download MP4 to computer

### 2️⃣ **Backend API** (For Developers) - `http://localhost:8000/docs`
- 📚 Interactive Swagger docs
- 🧪 Test all endpoints
- 🔄 Batch processing support

### 3️⃣ **Direct Files** (For Automation) - `backend/outputs/videos/`
- 📂 Access generated MP4 files
- 🔗 Stream via HTTP
- 💻 Programmatic access

**See [FRONTEND_BACKEND_INTEGRATION.md](FRONTEND_BACKEND_INTEGRATION.md) for complete guide on all 3 methods!**

---
## 🌟 Features

- ✅ **Instant Evaluation**: ML-based scoring (0-10) on technical accuracy, depth, clarity, relevance, completeness
- ✅ **AI Detection**: Identifies AI-generated responses with confidence scoring
- ✅ **Avatar Video Generation**: 
  - Text-to-Speech (pyttsx3)
  - Facial Animation (SadTalker - face, motion, expression)
  - Lip-Sync Refinement (Wav2Lip)
  - MP4 video output (1080x1080@25fps)
- ✅ **Interactive Frontend**: Role/Question/Answer input forms
- ✅ **Beautiful Video Modal**: Play, download, regenerate videos
- ✅ **Voice Input**: Record and transcribe answers (optional)
- ✅ **REST API**: Evaluate, generate, download endpoints
- ✅ **Production-Ready**: Error handling, validation, logging, Docker support

## 📊 What You Get

### For Each Interview:
1. **Evaluation Score** (0-10) with breakdown
2. **Strengths** - What was done well
3. **Areas for Improvement** - Constructive feedback  
4. **AI Detection Score** - Likelihood of AI generation
5. **Avatar Feedback Video** - Personalized MP4 with spoken feedback

### Avatar Video Includes:
- 🎭 Animated face with expressions
- 🎤 Natural speech synthesis from feedback
- 💋 Refined lip-sync for realism
- ⏱️ Typically 30-60 seconds per video

## 📊 Evaluation Dimensions

1. **Technical Accuracy** (25%) - Correct understanding of concepts
2. **Conceptual Depth** (25%) - Understanding beyond surface level  
3. **Clarity** (20%) - Clear and organized explanation
4. **Relevance** (15%) - Directly addresses the question
5. **Completeness** (15%) - Covers all aspects

## 🏗️ Architecture

```
AI Interview Evaluator
├── Backend (FastAPI + Python ML)
│   ├── Interview Evaluator (semantic scoring)
│   ├── AI Detector (ML-based detection)
│   └── Avatar Prompt Generator
├── Frontend (Vite + React)
│   ├── Voice Recorder Component
│   ├── Evaluation Form
│   ├── Results Display
│   └── Avatar Response Player
└── Docker Deployment
```

## 🚀 Quick Start (5-10 Minutes)

### Prerequisites
- Python 3.10+
- Node.js 16+

### Setup

**Terminal 1 - Backend:**
```bash
cd backend
pip install -r requirements.txt
python setup_avatar.py
python -m uvicorn backend.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm install
npm run dev
```

**Browser:**
Open `http://localhost:5173` and start evaluating! 🎉

See [QUICKSTART.md](backend/QUICKSTART.md) for detailed setup.

---

## 📊 How to View Videos

### 1. Frontend UI (Recommended)
```
http://localhost:5173
→ Fill form → Submit → View Avatar Response → Generate Video
→ Watch in modal or download
```

### 2. Backend API
```bash
curl -X POST "http://localhost:8000/video/generate" \
  -d '{"text": "Great job!"}'
```

### 3. Direct File Access
```bash
ls backend/outputs/videos/
# Download and play .mp4 files
```

See [FRONTEND_BACKEND_GUIDE.md](backend/FRONTEND_BACKEND_GUIDE.md) for complete guide.

---

Frontend runs on `http://localhost:5173`

### Using Docker Compose

```bash
# Build and run both services
docker-compose up --build

# Access
# Frontend: http://localhost:5173
# Backend: http://localhost:8000
```

## 📝 API Endpoints

### POST `/evaluate`
Evaluate an interview answer.

**Request:**
```json
{
  "role": "Senior Backend Engineer",
  "question": "Explain your approach to database scaling",
  "answer": "I would implement a caching strategy using Redis..."
}
```

**Response:**
```json
{
  "score": 8.5,
  "strengths": "good conceptual depth",
  "weakness": "lacks specific examples",
  "ai_probability": 0.15,
  "ai_reason": "Response shows natural language patterns",
  "style_classification": "Human-like",
  "avatar_prompt": "Your answer shows good..."
}
```

### GET `/health`
Health check endpoint.

## 🔧 Configuration

### Backend (.env)

```env
# Server
API_HOST=0.0.0.0
API_PORT=8000

# ML Models
SEMANTIC_MODEL=all-MiniLM-L6-v2
AI_DETECTOR_THRESHOLD=0.6

# Vidnoz Integration (Optional)
VIDNOZ_API_KEY=your_api_key
VIDNOZ_AVATAR_ID=your_avatar_id
```

### Frontend (.env)

```env
VITE_API_URL=http://localhost:8000
VITE_VIDNOZ_ENABLED=false
```

## 🤖 ML Models

- **Semantic Similarity**: `sentence-transformers/all-MiniLM-L6-v2`
- **AI Detection**: Custom RandomForest classifier
- **Feature Extraction**: Linguistic analysis (sentence patterns, vocabulary richness, etc.)

## 🎯 AI Detection Features

Detects AI-generated content by analyzing:
- Formal transition phrases ("Furthermore", "Moreover")
- Uniform sentence length
- Excessive clarity markers
- Lack of personal perspective
- Structured patterns typical of LLMs

## 🔐 Security

- CORS enabled globally (customize in production)
- Input validation on all endpoints
- Non-root Docker user
- Environment variable isolation

## 📦 Deployment

### AWS EC2
```bash
docker-compose -f docker-compose.yml up -d
```

### Google Cloud Run
```bash
gcloud run deploy ai-interviewer-backend --source .
```

### Azure Container Instances
```bash
az container create --resource-group mygroup --file docker-compose.yml
```

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm test
```

## 🎬 Vidnoz Integration

To enable avatar video responses:

1. Get API credentials from [Vidnoz](https://www.vidnoz.com/api-docs)
2. Set `VIDNOZ_API_KEY` and `VIDNOZ_AVATAR_ID` in `.env`
3. System will automatically generate videos for evaluations

## 📚 Project Structure

```
ai-interviewer/
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── config.py               # Configuration
│   ├── ml/
│   │   ├── evaluator.py        # Answer evaluation
│   │   ├── ai_detector.py      # AI detection engine
│   │   └── __init__.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── components/
│   │       ├── InterviewEvaluator.jsx
│   │       ├── EvaluationForm.jsx
│   │       ├── EvaluationResult.jsx
│   │       ├── VoiceRecorder.jsx
│   │       └── AvatarResponse.jsx
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── Dockerfile
│   ├── index.html
│   └── .env.example
├── docker-compose.yml
├── .gitignore
└── README.md
```

## 🔄 Workflow

1. User submits interview question and answer (or records voice)
2. Backend evaluates answer across 5 dimensions
3. ML model detects AI-generated content
4. Results displayed with detailed feedback
5. Optional: Avatar generates personalized video response via Vidnoz

## 📊 Evaluation Scoring

- **0-3**: Poor - Significant gaps, lacks depth
- **4-5**: Fair - Basic understanding, needs improvement
- **6-7**: Good - Solid answer with some areas for growth
- **8-9**: Excellent - Strong technical depth and clarity
- **10**: Outstanding - Comprehensive and articulate

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change port in vite.config.js or docker-compose.yml
```

### ML Models Not Loading
```bash
# Download models manually
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

### CORS Issues
- Ensure backend is running on correct port
- Update `VITE_API_URL` in frontend `.env`

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -am 'Add feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

## 📄 License

MIT License - See LICENSE file

## 🙏 Acknowledgments

- FastAPI for the modern API framework
- Sentence Transformers for semantic similarity
- scikit-learn for ML models
- Vite for lightning-fast frontend builds
- React for the UI framework

---

**Made with ❤️ for better technical interviews**
