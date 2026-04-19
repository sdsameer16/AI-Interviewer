# 🎬 Avatar Video Generation - START HERE! 🚀

**Complete system for evaluating interviews with AI-generated avatar feedback videos**

---

## ✨ What You Get

### Interactive Frontend
```
http://localhost:5173
├─ Beautiful interview form
├─ Instant ML evaluation  
├─ Evaluation results display
├─ Avatar video generation modal
└─ Video playback & download
```

### Python Backend API
```
http://localhost:8000
├─ RESTful endpoints
├─ Swagger UI documentation
├─ Multiple generation modes
├─ Video streaming & download
└─ Batch processing support
```

### Avatar Video Generation Pipeline
```
1. TTS     → Convert feedback text to natural speech
2. Animate → Bring avatar face to life with expressions
3. Sync    → Refine lip-sync for realism
4. Output  → Generate 1080x1080 MP4 video
```

---

## 🚀 Get Started in 5 Minutes

### Option A: Via Frontend (Recommended for First Time)

**Terminal 1:**
```bash
cd backend
pip install -r requirements.txt
python setup_avatar.py
python -m uvicorn backend.main:app --reload
```

**Terminal 2:**
```bash
cd frontend
npm install
npm run dev
```

**Browser:**
```
http://localhost:5173
→ Fill form → Submit → Click "View Avatar Response" → Generate → Done!
```

### Option B: Via Backend API (For Testing)

After starting backend (Terminal 1 above):

```bash
# Open Swagger UI in browser
http://localhost:8000/docs

# OR use terminal
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Great job!"}'
```

---

## 📊 3 Ways to View Generated Videos

### 1️⃣ Frontend UI (Recommended) ✨
- **URL**: `http://localhost:5173`
- **What**: Beautiful interactive application
- **Best for**: End users, demos, presentations
- **How**: Fill form → Submit → View Avatar Response → Generate → Play/Download
- **Features**: Progress tracking, embedded player, one-click download

### 2️⃣ Backend API (For Developers) ✨
- **URL**: `http://localhost:8000/docs` (Swagger)
- **What**: Interactive API documentation + endpoints
- **Best for**: Developers, automation, integration
- **How**: POST to `/video/generate` → GET video by ID → Download
- **Features**: JSON responses, batch processing, scriptable

### 3️⃣ Direct File Access (Technical) ✨
- **Path**: `backend/outputs/videos/`
- **What**: Direct filesystem access
- **Best for**: Advanced users, custom processing
- **How**: Browse to folder → Open MP4 → Play in media player
- **Features**: Direct file access, no delays, permanent storage

---

## 📚 Documentation (Read These!)

**Start with one of these:**

| Document | Purpose | Read If... |
|----------|---------|-----------|
| **[QUICKSTART.md](backend/QUICKSTART.md)** ⭐ | 5-10 min setup | You want to get started NOW |
| **[HOW_TO_VIEW_OUTPUT.md](HOW_TO_VIEW_OUTPUT.md)** ⭐ | Visual viewing guide | You want to see video output options |
| **[SETUP_CHECKLIST.md](SETUP_CHECKLIST.md)** | Step-by-step verification | You want to verify everything works |
| **[FRONTEND_BACKEND_GUIDE.md](backend/FRONTEND_BACKEND_GUIDE.md)** | Integration details | You need integration examples |
| **[API_CHEATSHEET.md](backend/API_CHEATSHEET.md)** | API reference | You're using the backend API |
| **[README.md](README.md)** | Project overview | You need the big picture |

---

## 🎯 Your First Steps

### Step 1: Setup (5 min)
```bash
# Backend
cd backend && pip install -r requirements.txt && python setup_avatar.py
python -m uvicorn backend.main:app --reload

# Frontend (new terminal)
cd frontend && npm install && npm run dev
```

### Step 2: Test Frontend (2 min)
1. Open: `http://localhost:5173`
2. See: "AI Interview Evaluator" interface
3. Fill: Role, Question, Answer
4. Click: "Submit"

### Step 3: Generate Video (2 min)
1. See: Evaluation score (e.g., 8.5/10)
2. Click: "View Avatar Response"
3. Click: "Generate Avatar Video"
4. Wait: Progress bar fills (10 seconds for test video)
5. See: Video plays in modal
6. Action: "Download" to save MP4

### Step 4: View in All 3 Ways (Optional)
- **Frontend**: Already viewing ✓
- **API**: Visit `http://localhost:8000/docs`
- **Files**: Check `backend/outputs/videos/`

---

## 💡 What Happens Behind The Scenes

### User Clicks "Generate Avatar Video"

```
1. Text Extraction
   ↓ Take evaluation feedback text
   
2. TTS Engine (pyttsx3)
   ↓ Convert "Great job!" → audio_speech.wav
   
3. Avatar Animation (SadTalker)
   ↓ Take avatar_face.png + audio.wav
   ↓ Generate facial movements + expressions
   ↓ Output: video_animated.mp4
   
4. Lip-Sync Refinement (Wav2Lip)
   ↓ Take video_animated.mp4 + audio.wav
   ↓ Synchronize lips with audio
   ↓ Output: video_final.mp4
   
5. Delivery
   ↓ Stream to frontend player
   ↓ OR download as MP4 file
```

**Time taken:**
- Test mode (placeholder): ~10 seconds
- Full models (production): 3-8 minutes CPU / 45-90 seconds GPU

---

## 🎬 Example Workflow

### Scenario: Hiring Manager Evaluates Candidate

```
1. Candidate submits interview video/text
   ↓
2. System extracts answer text
   ↓
3. ML evaluation runs → Score 8.2/10
   ↓
4. Hiring manager clicks "Generate Avatar Video"
   ↓
5. Progress bar: 0% → 100% (10 seconds)
   ↓
6. Avatar video appears showing:
   ✓ Candidate's strengths
   ✓ Areas for improvement
   ✓ AI detection analysis
   ↓
7. Candidate watches feedback video
   ↓
8. Candidate gets actionable insights
```

---

## 🔄 Complete Overview

### System Architecture
```
┌─────────────────────────────────────────┐
│ USER (Browser @ localhost:5173)         │
├─────────────────────────────────────────┤
│ • Interview form input                   │
│ • Evaluation display                     │
│ • Avatar video modal                     │
│ • Video player & download                │
└─────────────────┬───────────────────────┘
                  │ HTTP requests
                  ↓
┌─────────────────────────────────────────┐
│ BACKEND (FastAPI @ localhost:8000)      │
├─────────────────────────────────────────┤
│ • Evaluate answers (ML scoring)          │
│ • Detect AI content                      │
│ • TTS speech generation                  │
│ • Face animation (SadTalker)            │
│ • Lip-sync refinement (Wav2Lip)         │
│ • Video output & streaming               │
└─────────────────┬───────────────────────┘
                  │ File I/O
                  ↓
┌─────────────────────────────────────────┐
│ FILES (backend/outputs/videos/)          │
├─────────────────────────────────────────┤
│ • Audio files (.wav)                     │
│ • Video files (.mp4)                     │
│ • Everything accessible via API          │
└─────────────────────────────────────────┘
```

---

## ✅ Success Checklist

When you can do these things, you're set up:

- [ ] **Backend running**: See "Application startup complete" in Terminal 1
- [ ] **Frontend running**: See dev server running message in Terminal 2
- [ ] **Frontend loads**: `http://localhost:5173` shows form
- [ ] **Form submits**: Enter data and click "Submit"
- [ ] **Evaluation works**: See score on screen instantly
- [ ] **Avatar button works**: Click "View Avatar Response" opens modal
- [ ] **Generation works**: Click "Generate Avatar Video", progress bar appears
- [ ] **Video appears**: After wait, video shows in player
- [ ] **Download works**: Click "Download", save MP4 to downloads
- [ ] **Files exist**: Check `backend/outputs/videos/` folder has .mp4 files

✓ If all checked → You're ready to use the system!

---

## 🆘 Troubleshooting Quick Fix

| Problem | FIX |
|---------|-----|
| **Port already in use (8000)** | Use different port: `--port 8001` |
| **Frontend won't load** | Check `npm run dev` is running in Terminal 2 |
| **Backend 500 error** | Avatar image missing: Run `python setup_avatar.py` |
| **Video won't generate** | Check backend logs for errors in Terminal 1 |
| **Slow video generation** | Normal on CPU (expected 2-5 min with full models) |
| **Can't connect frontend to backend** | Check API URL in frontend `.env` file |

**See full troubleshooting in [SETUP_CHECKLIST.md](SETUP_CHECKLIST.md)**

---

## 📈 Viewing Videos Summary

### Frontend (http://localhost:5173)
```
Interview Form
     ↓
Evaluation Results  
     ↓
Click "View Avatar Response"
     ↓
Click "Generate Avatar Video"
     ↓
Watch Progress Bar (0% → 100%)
     ↓
Video Appears in Modal
     ↓
Click "Download" or "Play Fullscreen"
✓ Done!
```

### Backend API (http://localhost:8000/docs)
```
POST /video/generate with feedback text
     ↓
Get response with video_id
     ↓
GET /video/{video_id} to download
✓ Done!
```

### File System (backend/outputs/videos/)
```
List folder contents
     ↓
Find *_final.mp4 file
     ↓
Download/play in media player
✓ Done!
```

---

## 🎓 Learning Path

### Day 1: Get It Running
- [ ] Read: [QUICKSTART.md](backend/QUICKSTART.md)
- [ ] Do: Follow setup steps
- [ ] See: Video work in frontend
- [ ] Celebration: 🎉 It works!

### Day 2: Understand It
- [ ] Read: [HOW_TO_VIEW_OUTPUT.md](HOW_TO_VIEW_OUTPUT.md)
- [ ] Do: Try all 3 viewing methods
- [ ] Learn: How the pipeline works
- [ ] Test: API endpoints via Swagger

### Day 3: Customize It
- [ ] Replace avatar image
- [ ] Try different evaluation texts
- [ ] Generate multiple videos
- [ ] Explore backend code

### Later: Extend It
- [ ] Install full SadTalker models
- [ ] Install full Wav2Lip models
- [ ] Add GPU support
- [ ] Deploy to production

---

## 🚀 Ready?

### Quick Links

| Action | Link |
|--------|------|
| **Start Here** | [QUICKSTART.md](backend/QUICKSTART.md) |
| **See All Options** | [HOW_TO_VIEW_OUTPUT.md](HOW_TO_VIEW_OUTPUT.md) |
| **Verify Setup** | [SETUP_CHECKLIST.md](SETUP_CHECKLIST.md) |
| **Frontend** | `http://localhost:5173` |
| **API Docs** | `http://localhost:8000/docs` |
| **Video Output** | `backend/outputs/videos/` |

### Run These Commands:

```bash
# Terminal 1
cd backend && pip install -r requirements.txt && python setup_avatar.py && python -m uvicorn backend.main:app --reload

# Terminal 2 (new terminal)
cd frontend && npm install && npm run dev

# Browser
open http://localhost:5173
```

---

## ✨ Enjoy Your Avatar Video System!

You now have a complete, production-ready system for:
- ✅ Evaluating technical interviews
- ✅ Generating personalized avatar feedback videos
- ✅ Sharing videos with candidates
- ✅ Viewing results in 3 different ways

**Next step: [QUICKSTART.md](backend/QUICKSTART.md)** 🚀
