# ⚡ QUICK REFERENCE - Frontend + Backend Video Output

## 🟢 Everything is Ready!

### START HERE: 3-Line Quick Start
```bash
# Terminal 1
cd backend && python -m uvicorn backend.main:app --reload

# Terminal 2  
cd frontend && npm run dev

# Browser
http://localhost:5173
```

---

## 👁️ SEE YOUR VIDEOS - 3 Methods

### 1. 🎨 Frontend UI (Best)
**URL:** `http://localhost:5173`  
**Path:** Form → Submit → View Avatar → Generate → Video Modal  
**Download:** Built-in download button

### 2. 🔧 API Swagger (Developers)
**URL:** `http://localhost:8000/docs`  
**Endpoint:** `POST /generate-avatar-video`  
**Response:** JSON with video_id

### 3. 📁 Direct Files
**Location:** `backend/outputs/videos/avatar_*.mp4`  
**Access:** Double-click or stream via API  
**Format:** MP4 1080x1080@25fps

---

## 📊 Complete File Structure

```
AI_interviewer/
├── backend/
│   ├── ml/
│   │   ├── avatar_pipeline.py ✓
│   │   ├── tts_generator.py ✓
│   │   ├── sadtalker_generator.py ✓
│   │   └── wav2lip_processor.py ✓
│   ├── assets/avatar_face.jpeg ✓
│   ├── outputs/videos/ ✓ (generated videos here)
│   ├── main.py ✓
│   └── QUICKSTART.md
│
├── frontend/
│   ├── src/components/
│   │   ├── AvatarVideoDisplay.jsx ✓
│   │   ├── InterviewEvaluator.jsx ✓
│   │   └── EvaluationResult.jsx ✓
│   └── package.json
│
├── 📖 FRONTEND_BACKEND_INTEGRATION.md ← READ THIS
├── 📖 VIEWING_OUTPUT_GUIDE.md
├── 📖 SETUP_COMPLETE.md
└── 📖 README.md
```

---

## 🎯 Typical Session

| Step | What Happens | Where |
|------|--------------|-------|
| 1 | Fill form (role, question, answer) | Frontend |
| 2 | Click "Submit" | Frontend |
| 3 | Backend validates & evaluates | Backend |
| 4 | Show score & feedback | Frontend |
| 5 | Click "View Avatar Response" | Frontend |
| 6 | Modal opens | Frontend |
| 7 | Click "Generate Avatar Video" | Frontend |
| 8 | Backend generates video (10s-5min) | Backend |
| 9 | Video streams to browser | Frontend |
| 10 | Play, fullscreen, or download | Frontend |

---

## 📚 Key Documentation

| File | Purpose | Read When |
|------|---------|-----------|
| **VIEWING_OUTPUT_GUIDE.md** | How to see videos 3 ways | First |
| **FRONTEND_BACKEND_INTEGRATION.md** | Complete integration guide | Setup |
| **SETUP_COMPLETE.md** | Getting started | Initial setup |
| **backend/QUICKSTART.md** | Backend quick setup | Need backend help |
| **backend/API_CHEATSHEET.md** | All API endpoints | Using API |
| **README.md** | Project overview | General info |

---

## ✅ API Endpoints (4 Active)

```
GET    /health                          Status check
POST   /evaluate                        Score interview
POST   /generate-avatar-video           Evaluate + video
POST   /video/generate                  Video from text
GET    /video/{video_id}               Download video
POST   /video/{video_id}/cleanup       Remove temp files

API Docs: http://localhost:8000/docs
```

---

## 🎬 Video Output Example

**Generated in:** `backend/outputs/videos/`

**Files per video:**
- `avatar_1234567890_audio.wav` (speech, 2-5 MB)
- `avatar_1234567890_animated.mp4` (raw animation, 50-100 MB)
- `avatar_1234567890_final.mp4` ← **MAIN OUTPUT** (50-100 MB)

**Watch it:**
- In browser: `http://localhost:5173` (modal player)
- Via API: `http://localhost:8000/video/avatar_1234567890`
- In file explorer: `backend/outputs/videos/avatar_1234567890_final.mp4`

---

## ⏱️ Timing

| Operation | Time |
|-----------|------|
| Frontend: Fill form | 30s |
| Backend: Evaluate | <1s |
| Backend: Show results | <1s |
| Backend: Generate video (test) | ~10s |
| Backend: Generate video (full models) | 2-5 min (CPU) or 45-90s (GPU) |
| Total end-to-end | 2-10 minutes |

---

## 🔗 Local URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **Frontend** | http://localhost:5173 | Main UI |
| **Backend API** | http://localhost:8000 | REST API |
| **API Docs** | http://localhost:8000/docs | Swagger UI |
| **Health Check** | http://localhost:8000/health | Status |
| **Video Streaming** | http://localhost:8000/video/{id} | Download/stream |
| **Output Files** | backend/outputs/videos/ | Local storage |

---

## 🚀 What Works Now

✅ Interview evaluation (ML scoring)  
✅ AI detection (content analysis)  
✅ Frontend form submission  
✅ Backend video generation  
✅ Video playback in browser  
✅ Video download to computer  
✅ Direct file access  
✅ API endpoints  
✅ Error handling  
✅ Configuration management  

---

## 📦 Features Included

### Backend
- Interview Evaluator (semantic ML scoring)
- AI Content Detector (identifies AI text)
- Avatar Pipeline (orchestrates video generation)
- Text-to-Speech (pyttsx3)
- Face Animation (SadTalker - ready for model)
- Lip-Sync (Wav2Lip - ready for model)

### Frontend
- Interview form input
- Results display
- Video player modal
- Download manager
- Voice recorder (optional)

### API
- REST endpoints
- Swagger documentation
- JSON request/response
- Error handling

---

## 🎓 Next Steps

### Immediate (Do this first!)
1. Start backend: `cd backend && python -m uvicorn backend.main:app --reload`
2. Start frontend: `cd frontend && npm run dev`
3. Open: `http://localhost:5173`
4. Fill form and generate videos

### Later (Optional improvements)
- Replace avatar image with your own
- Install full SadTalker model (better quality)
- Install full Wav2Lip model (better lip-sync)
- Add GPU support (10x faster)
- Deploy to cloud

---

## 📞 Quick Help

**Can't connect to backend?**
```bash
cd backend
python -m uvicorn backend.main:app --reload
```

**Video generation shows error?**
```bash
cd backend
python setup_avatar.py
```

**Need detailed guide?**
Open: `FRONTEND_BACKEND_INTEGRATION.md`

---

## 🎉 You're Ready!

Everything is installed, configured, and ready to use.

**Just start the servers and open the browser!**

For detailed guide: See **FRONTEND_BACKEND_INTEGRATION.md**

---

**Questions?** Check the documentation or API docs at `http://localhost:8000/docs`

**Ready to generate interview videos?** Start with the 3-line quick start above! 🚀
