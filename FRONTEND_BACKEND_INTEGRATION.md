# Frontend + Backend Integration Guide

## 🎯 Complete Setup & Testing

This guide shows how to run everything together and see the output in **both frontend UI and backend**.

---

## 📋 Prerequisites Check

Before starting, verify you have:
- ✅ Python 3.10+: `python --version`
- ✅ Node.js 16+: `node --version`
- ✅ npm: `npm --version`
- ✅ Backend dependencies installed: `pip list | grep fastapi`
- ✅ Avatar image created: `backend/assets/avatar_face.jpeg`

---

## 🚀 Full Setup (Step-by-Step)

### Terminal 1: Start Backend

```bash
# Navigate to project root
cd d:\AI_interviewer

# Go to backend
cd backend

# Install dependencies (if not done)
pip install -r requirements.txt

# Create avatar (if not done)
python setup_avatar.py

# Start server
python -m uvicorn backend.main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete
```

✅ Backend ready at: `http://localhost:8000`
📖 API docs at: `http://localhost:8000/docs`

---

### Terminal 2: Start Frontend

```bash
# Navigate to project root
cd d:\AI_interviewer

# Go to frontend
cd frontend

# Install dependencies (if not done)
npm install

# Start development server
npm run dev
```

**Expected output:**
```
  VITE v4.x.x  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

✅ Frontend ready at: `http://localhost:5173`

---

## 👁️ Viewing Output - Both Integrated & Separate

### View 1: Integrated Frontend UI (Complete Experience) ⭐

**Best for:** End users, candidates, demonstrations

**Steps:**

1. **Open Frontend**: `http://localhost:5173`
   ![Screenshot of AI Interview Evaluator header]

2. **Enter Interview Details**
   ```
   Role: Backend Engineer
   Question: Explain your system design for a social media feed
   Answer: I would use a microservices architecture with caching layers...
   ```

3. **Submit for Evaluation**
   - System runs ML evaluation
   - Shows score and feedback
   - Button appears: "View Avatar Response"

4. **Click "View Avatar Response"**
   - Opens modal dialog
   - Shows evaluation summary
   - Button: "Generate Avatar Video"

5. **Click "Generate Avatar Video"**
   - Shows progress: "🎬 Generating avatar video with feedback..."
   - Progress bar fills (0-100%)
   - Wait 10 seconds (or more with full models)

6. **Video Plays in Modal**
   ```
   ┌─────────────────────────────────┐
   │  🎬 Avatar Feedback Video       │
   │  ┌─────────────────────────────┐│
   │  │    Video Playing Here       ││
   │  │  [Avatar face with audio]   ││
   │  │  Speaking feedback...       ││
   │  └─────────────────────────────┘│
   │  [Play Fullscreen] [Download]   │
   └─────────────────────────────────┘
   ```

7. **Video Actions:**
   - **Play Fullscreen** - Full-screen video player
   - **Download** - Saves to browser downloads
   - **Generate Again** - Create new video

---

### View 2: Backend API Docs (For Developers) 🔧

**Best for:** Testing, API integration, batch processing

**Access:** `http://localhost:8000/docs`

**Steps:**

1. Go to: `http://localhost:8000/docs`
   - See all API endpoints
   - Interactive Swagger UI

2. Find endpoint: `POST /generate-avatar-video`

3. Click "Try it out"

4. Fill request body:
   ```json
   {
     "role": "DevOps Engineer",
     "question": "How do you manage CI/CD pipelines?",
     "answer": "I use GitHub Actions with automated testing and deployment..."
   }
   ```

5. Click "Execute"

6. See response:
   ```json
   {
     "evaluation": {
       "score": 8.2,
       "strengths": "Clear understanding of automation...",
       "weakness": "Could discuss monitoring more...",
       "ai_probability": 0.08,
       "ai_reason": "Natural conversational flow...",
       "style_classification": "detailed",
       "avatar_prompt": "Your answer shows clear understanding..."
     },
     "video": {
       "success": true,
       "video_id": "avatar_1234567890",
       "video_path": "/outputs/videos/avatar_1234567890_final.mp4",
       "message": "Avatar video generated successfully"
     }
   }
   ```

7. Download video via: `GET /video/{video_id}`

---

### View 3: Direct File Access (Advanced) 📁

**Best for:** Developers, batch processing, automation

**Steps:**

1. Open file explorer: `d:\AI_interviewer\backend\outputs\videos\`

2. List generated files:
   ```
   avatar_1234567890_audio.wav        (TTS speech)
   avatar_1234567890_animated.mp4     (SadTalker animation)
   avatar_1234567890_final.mp4        ← Final video ✓
   ```

3. Play `.mp4` file directly in any video player

4. Or stream via backend:
   ```bash
   curl http://localhost:8000/video/avatar_1234567890 -o my_video.mp4
   ```

---

## 🔄 Complete End-to-End Flow

```
User Interface (Frontend)
      ↓
  http://localhost:5173
      ↓
[Input Form]
  - Role
  - Question  
  - Answer
      ↓
[Submit Button]
      ↓
Call Backend: POST /evaluate
      ↓
Backend (Python FastAPI)
  - InterviewEvaluator (scores answer)
  - AIDetector (checks for AI)
      ↓
[Show Results in Frontend]
  - Score
  - Strengths
  - Weaknesses
      ↓
[View Avatar Response Button]
      ↓
[Generate Avatar Video Button]
      ↓
Call Backend: POST /generate-avatar-video
      ↓
Backend Pipeline:
  1. TTS: Text → Audio
  2. SadTalker: Audio + Face → Animation
  3. Wav2Lip: Animation + Audio → Refined Video
      ↓
Save: backend/outputs/videos/avatar_*.mp4
      ↓
Stream back to Frontend
      ↓
[Play in Video Player]
  - Play
  - Download
  - Generate Again
```

---

## 🧪 Test Scenarios

### Test 1: Quick Frontend Test
```
1. Open: http://localhost:5173
2. Fill dummy data
3. Click Submit
4. View Avatar Response
5. Generate video
6. Watch in modal
Result: ✅ End-to-end frontend flow works
```

### Test 2: API-Only Test
```
1. curl -X POST http://localhost:8000/video/generate \
     -d '{"text": "Test feedback"}'
2. curl http://localhost:8000/video/{video_id} -o test.mp4
3. Open test.mp4 in player
Result: ✅ Backend pipeline works
```

### Test 3: Integrated Test
```
1. Frontend submits interview answer
2. Backend evaluates
3. Frontend shows results
4. Click "Generate Video"
5. Backend generates video
6. Frontend plays video
7. Download video
Result: ✅ Full integration works
```

---

## ⚠️ Troubleshooting

### Frontend shows "Cannot connect to Backend"
```
✗ Problem: Backend not running
✓ Solution: Start backend with:
  cd backend && python -m uvicorn backend.main:app --reload
```

### Video generation shows error message
```
✗ Problem: Avatar image not found
✓ Solution: Run:
  cd backend && python setup_avatar.py
```

### Video generates but won't play in frontend
```
✗ Problem: CORS issue
✓ Solution: Backend .env has CORS enabled (should work)
  If issue persists, check backend logs
```

### Download button doesn't work
```
✗ Problem: Browser security or network issue
✓ Solution: Try downloading via API instead:
  curl http://localhost:8000/video/{video_id} -o video.mp4
```

### Slow video generation
```
✗ Problem: CPU-bound (normal on CPU)
✓ Solution:
  • Test shows ~10s (expected with placeholder)
  • With full SadTalker: 2-5 minutes on CPU
  • Add GPU for 10x speedup
```

---

## 📊 What Each Component Does

### Frontend (`http://localhost:5173`)
- 🎨 User interface for interviews
- 📝 Form input for questions/answers
- 📊 Display evaluation results
- 🎬 Play generated videos
- 💾 Download videos

### Backend (`http://localhost:8000`)
- 📝 Evaluate interview answers
- 🔍 Detect AI-generated content
- 🎤 Generate speech from text (TTS)
- 🎬 Create facial animations (SadTalker)
- 👄 Refine lip-sync (Wav2Lip)
- 📁 Store output videos

### Database (Optional)
- 💾 Store evaluation scores
- 📹 Store video metadata
- 👤 Track candidate progress

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| **QUICKSTART.md** | Quick 5-min setup |
| **FRONTEND_INTEGRATION.md** | Frontend component details |
| **API_CHEATSHEET.md** | API endpoint reference |
| **PRODUCTION_MODELS.md** | Install full SadTalker + Wav2Lip |
| **IMPLEMENTATION_SUMMARY.md** | Full project overview |

---

## 🎓 Next Steps

### Immediate (Working Now)
- [x] Start both servers
- [x] Test frontend form submission
- [x] Generate video and view in UI
- [x] Download video

### Short Term (Enhance)
- [ ] Upload custom avatar image
- [ ] Customize avatar prompt
- [ ] Add more evaluation metrics
- [ ] Store evaluation history

### Long Term (Production)
- [ ] Install full SadTalker + Wav2Lip
- [ ] Add GPU acceleration
- [ ] Deploy to cloud (AWS, GCP, Azure)
- [ ] Add database integration
- [ ] Create admin dashboard

---

## ✅ Verification Checklist

Before you're done, verify:

- [ ] Backend running on `http://localhost:8000`
- [ ] Frontend running on `http://localhost:5173`
- [ ] API docs accessible: `http://localhost:8000/docs`
- [ ] Avatar image exists: `backend/assets/avatar_face.jpeg`
- [ ] Can submit form on frontend
- [ ] Can generate video from frontend
- [ ] Video plays in modal player
- [ ] Can download video
- [ ] Can access API via Swagger UI
- [ ] Files saved to `backend/outputs/videos/`

---

## 🎉 Success!

If you can:
1. ✅ Fill form and submit on frontend
2. ✅ See evaluation results
3. ✅ Generate avatar video
4. ✅ Watch video in browser
5. ✅ Download video file

**Then everything is working perfectly!** 🚀

---

## 📞 Getting Help

**For Frontend Issues:**
- Check browser console: `F12` → Console tab
- Check Vite dev server terminal

**For Backend Issues:**
- Check backend terminal for error messages
- View API docs: `http://localhost:8000/docs`
- Check logs with: `tail -f server.log`

**For API Issues:**
- Use Swagger UI: `http://localhost:8000/docs`
- Test with curl: See API_CHEATSHEET.md

---

**Now go generate some avatar videos!** 🎬✨
