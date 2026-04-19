# Quick Start: SadTalker + Wav2Lip Avatar Video Generation

## 🚀 Complete Integrated Setup - 10 Minutes

> **📌 For complete frontend + backend integration guide, see [FRONTEND_BACKEND_INTEGRATION.md](../FRONTEND_BACKEND_INTEGRATION.md)**

This quick start covers:
- Backend setup (Python/FastAPI)
- Frontend setup (React/Vite)  
- How to view videos in **3 ways**:
  1. 🎨 **Frontend UI** (recommended for users)
  2. 🔧 **Backend API** (for developers)
  3. 📁 **Direct files** (for advanced users)

### Prerequisites
- Python 3.10+
- Node.js 16+
- GPU optional (works on CPU)

### Step 1: Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Create Sample Avatar
```bash
# From backend directory
python setup_avatar.py

# This creates: backend/assets/avatar_face.png
# For production, replace with your own avatar image:
# - Size: 512x512+ pixels
# - Format: PNG/JPG
# - Face: Front-facing, well-lit
```

### Step 3: Install Frontend Dependencies
```bash
cd ../frontend
npm install
```

### Step 4: Start Backend Server (Terminal 1)
```bash
# From root directory
cd backend
python -m uvicorn backend.main:app --reload --port 8000
```

✅ Backend running at: `http://localhost:8000`
📖 API Docs: `http://localhost:8000/docs`

### Step 5: Start Frontend Server (Terminal 2)
```bash
# From root directory
cd frontend
npm run dev
```

✅ Frontend running at: `http://localhost:5173` (or your shown URL)

### Step 6: Open in Browser

Go to: **`http://localhost:5173`**

You should see:
```
┌─────────────────────────────────────┐
│   AI Interview Evaluator            │
│  Get instant feedback on your       │
│  technical interview responses      │
└─────────────────────────────────────┘
```

---

## 📊 View Video Output - 3 Ways

### ✨ Method 1: Frontend UI (Recommended for Users)

**This is the PRIMARY way to see videos!**

1. Open browser: `http://localhost:5173`

2. **Enter Interview Details:**
   ```
   Role: Backend Engineer
   Question: How do you design a microservices system?
   Answer: I would start with domain-driven design...
   ```

3. **Click Submit** → See evaluation score + feedback

4. **Click "View Avatar Response"** → Opens modal

5. **Click "Generate Avatar Video"** → Shows progress

6. **Watch Video** → Plays in modal with controls:
   - ▶️ Play/Pause
   - 🔊 Volume
   - ⛶ Fullscreen
   
7. **Actions:**
   - **Play Fullscreen** - Opens in fullscreen
   - **Download** - Saves MP4 to downloads folder
   - **Generate Again** - Create new video

**What you'll see:**
- Avatar face with expressions
- Animated mouth movements
- Spoken evaluation feedback
- Professional presentation

---

### 🔧 Method 2: Backend API - Swagger UI (For Developers)

**Interactive API testing tool**

1. Go to: `http://localhost:8000/docs`

2. Find: `POST /generate-avatar-video`

3. Click "Try it out"

4. Fill the request:
   ```json
   {
     "role": "Frontend Developer",
     "question": "Explain your React optimization techniques",
     "answer": "I use memoization, lazy loading, and code splitting..."
   }
   ```

5. Click "Execute"

6. See full response with:
   - Evaluation score
   - Strengths and weaknesses
   - AI detection results
   - Video ID and path

7. Download: Use `GET /video/{video_id}`

---

### 🔧 Method 2B: Backend API - Terminal/cURL

**For batch processing or automation**

```bash
# Generate video from text
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Excellent response! Work on communication skills.",
    "video_id": "my_feedback"
  }'

# Response
{
  "success": true,
  "video_id": "my_feedback",
  "video_path": "/path/to/avatar_my_feedback_final.mp4",
  "message": "Video generated successfully"
}

# Download video
curl "http://localhost:8000/video/my_feedback" -o feedback.mp4

# View generated files
dir backend\outputs\videos\  # Windows
ls -lah backend/outputs/videos/  # Mac/Linux
```

---

### 📁 Method 3: Direct File Access (Advanced)

**For developers working with files directly**

1. Open file explorer: `backend/outputs/videos/`

2. List of generated files per video:
   ```
   avatar_1234567890_audio.wav       → TTS generated speech
   avatar_1234567890_animated.mp4    → SadTalker animation
   avatar_1234567890_final.mp4       → Final video ✓
   ```

3. **Play videos:**
   - Double-click `.mp4` file in explorer
   - Or drag to browser
   - Or open with media player

4. **Download programmatically:**
   ```bash
   curl http://localhost:8000/video/avatar_1234567890 -o my_video.mp4
   ```

---

## 🎯 Complete Example: Evaluate + Generate + Download

**Full workflow via frontend:**

1. Frontend: Fill form → Click Submit
2. Backend: Evaluate answer
3. Frontend: Show score → Click "View Avatar Response"
4. Frontend: Click "Generate Avatar Video" → Wait for generation
5. Frontend: Video plays in modal
6. Frontend: Click "Download" → Video saved to downloads

**Or via API + cURL:**

```bash
# 1. Evaluate + Generate (complete pipeline)
curl -X POST "http://localhost:8000/generate-avatar-video" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Backend Engineer",
    "question": "Design a distributed cache",
    "answer": "I would use Redis with consistent hashing..."
  }' > result.json

# 2. Extract video ID
VIDEO_ID=$(cat result.json | grep -o '"video_id":"[^"]*' | cut -d'"' -f4)
echo "Video ID: $VIDEO_ID"

# 3. Download
curl "http://localhost:8000/video/$VIDEO_ID" -o feedback.mp4
echo "Downloaded to: feedback.mp4"
```

**Response includes:**
```json
{
  "evaluation": {
    "score": 8.7,
    "strengths": "Clear architectural thinking...",
    "weakness": "Could discuss scalability...",
    "ai_probability": 0.12,
    "ai_reason": "Natural speaking style with examples...",
    "avatar_prompt": "Your answer shows clear architectural thinking..."
  },
  "video": {
    "success": true,
    "video_id": "avatar_1234567890",
    "video_path": "/outputs/videos/avatar_1234567890_final.mp4"
  }
}
```

---

## 📁 Output Files Location

**All generated videos saved to:**
```
backend/
└── outputs/
    └── videos/
        ├── avatar_1234567890_audio.wav       (generated speech)
        ├── avatar_1234567890_animated.mp4    (SadTalker output)
        └── avatar_1234567890_final.mp4       ✓ (final video - download this)
```

**Access via:**
```bash
# Direct download
curl http://localhost:8000/video/avatar_1234567890 -o video.mp4

# Or in browser
http://localhost:8000/video/avatar_1234567890
```

---

## ⏱️ Processing Time

| Scenario | CPU | GPU | Notes |
|----------|-----|-----|-------|
| Test (placeholder) | ~10s | ~10s | Quick for testing |
| With SadTalker only | 2-3 min | 30s | Face animation |
| Full pipeline | 3-8 min | 45-90s | + Lip-sync refinement |

---

## 🎯 Example Workflows

### Workflow 1: Interview Candidate Feedback (Frontend)
```
1. Candidate interviews (or submits text)
2. System evaluates answer automatically
3. Show score on screen
4. Candidate clicks "View Avatar Response"
5. AI avatar generates personalized feedback video
6. Candidate can download video
7. Uses it for portfolio or self-improvement
```

### Workflow 2: Batch Generate Feedback (Command Line)
```bash
#!/bin/bash
# Generate videos for multiple candidates

for i in {1..5}; do
  curl -X POST "http://localhost:8000/video/generate" \
    -d "{\"text\": \"Feedback for candidate $i\", \"video_id\": \"candidate_$i\"}"
  
  echo "Generated: candidate_$i"
  sleep 2
done

# Download all
for i in {1..5}; do
  curl "http://localhost:8000/video/candidate_$i" \
    -o "feedback_candidate_$i.mp4"
done
```

### Workflow 3: Integration with Chat App
```python
# Use in chat application
from requests import post as http_post

def get_avatar_feedback(feedback_text):
    response = http_post(
        "http://localhost:8000/video/generate",
        json={"text": feedback_text}
    )
    return response.json()['video_id']

video_id = get_avatar_feedback("Great job! Keep practicing.")
video_url = f"http://localhost:8000/video/{video_id}"
# Embed video_url in chat message
```

---

## 🔧 Troubleshooting

### Frontend Issues

| Issue | Solution |
|-------|----------|
| Page won't load | Check `npm run dev` is running on Terminal 2 |
| Can't submit form | Check backend API running on Terminal 1 |
| Video won't generate | Check `python setup_avatar.py` was run |
| Video won't play | Try "Play Fullscreen" instead of embedded |
| Download doesn't work | Check browser download folder |

### Backend Issues

| Issue | Solution |
|-------|----------|
| Port 8000 in use | Use `--port 8001` |
| Avatar not found | Run `python setup_avatar.py` |
| TTS no sound | On Linux: `sudo apt-get install espeak` |
| Slow generation | Normal on CPU (expected 2-5 min) |
| File permission error | Ensure `backend/outputs/` directory writable |

### Quick Fixes

```bash
# Verify backend is running
curl http://localhost:8000/health

# Verify frontend can reach backend
# In browser DevTools Console:
fetch('http://localhost:8000/health').then(r => r.json()).then(console.log)

# Check if avatar exists
ls -la backend/assets/avatar_face.png

# Check if videos were generated
ls -la backend/outputs/videos/

# Restart everything
# Terminal 1: Ctrl+C, then: python -m uvicorn backend.main:app --reload
# Terminal 2: Ctrl+C, then: npm run dev
```

---

## 🚀 Next Steps

### Using Right Now:
- ✅ Setup complete!
- ✅ Visit `http://localhost:5173`
- ✅ Submit an interview answer
- ✅ Generate and view avatar video

### For Production Quality Videos:
- See [PRODUCTION_MODELS.md](PRODUCTION_MODELS.md)
- Install full SadTalker model
- Install full Wav2Lip model
- Get GPU support for 10x speedup

### For Custom Avatar:
- Replace `backend/assets/avatar_face.png`
- Use your own image (512x512+ pixels)
- Restart backend
- Generate new videos

### For API Integration:
- See [API_CHEATSHEET.md](API_CHEATSHEET.md)
- Use `/generate-avatar-video` endpoint
- Or use `/video/generate` + `/video/{video_id}`
- Build custom frontend if needed

---

## 📚 Documentation

- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Project overview
- **[AVATAR_SETUP.md](AVATAR_SETUP.md)** - Detailed setup guide
- **[PRODUCTION_MODELS.md](PRODUCTION_MODELS.md)** - Full model integration
- **[API_CHEATSHEET.md](API_CHEATSHEET.md)** - API reference

## 📞 Help

**Interactive API Docs:**
```
http://localhost:8000/docs     (Swagger UI)
http://localhost:8000/redoc    (ReDoc)
```

**View logs:**
```bash
# Backend logs shown in Terminal 1
# Frontend logs shown in Terminal 2
```

---

## ✨ Features

✅ Interview evaluation with ML  
✅ TTS speech generation  
✅ SadTalker facial animation  
✅ Wav2Lip lip-sync refinement  
✅ MP4 video output  
✅ Frontend UI  
✅ Backend API  
✅ Download & playback  
✅ CPU optimized  
✅ Ready for GPU upgrade  

---

**Ready to start? Go to `http://localhost:5173`! 🎉**
