# 🚀 Complete Setup Checklist

## ✅ Pre-Flight Checklist

### System Requirements
- [ ] Python 3.10+ installed: `python --version`
- [ ] Node.js 16+ installed: `node --version`
- [ ] npm installed: `npm --version`
- [ ] 1GB free disk space
- [ ] Internet connection (for first-time setup)

### Project Structure Check
```
d:\AI_interviewer\
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── setup_avatar.py
│   ├── .env
│   ├── ml/
│   │   ├── avatar_pipeline.py
│   │   ├── tts_generator.py
│   │   ├── sadtalker_generator.py
│   │   └── wav2lip_processor.py
│   ├── assets/           (created by setup_avatar.py)
│   └── outputs/videos/   (created by setup_avatar.py)
└── frontend/
    ├── src/
    │   ├── components/
    │   │   ├── AvatarVideoDisplay.jsx   (NEW! ✨)
    │   │   ├── InterviewEvaluator.jsx   (UPDATED ✨)
    │   │   ├── EvaluationResult.jsx
    │   │   ├── EvaluationForm.jsx
    │   │   └── VoiceRecorder.jsx
    │   └── ...
    └── package.json
```

---

## 🔧 Backend Setup (Terminal 1)

### Step 1: Install Packages
```bash
cd backend
pip install -r requirements.txt
```
- [ ] Command runs without errors
- [ ] See: `Successfully installed ...`

### Step 2: Create Avatar
```bash
python setup_avatar.py
```
- [ ] See: `✓ Sample avatar created: backend/assets/avatar_face.png`
- [ ] Verify: `ls assets/avatar_face.png` shows file exists
- [ ] Output: Success message with file path

### Step 3: Check Environment
```bash
cat .env
```
- [ ] See:
  ```
  API_HOST=0.0.0.0
  API_PORT=8000
  AVATAR_FACE_PATH=assets/avatar_face.png
  AVATAR_OUTPUT_DIR=outputs/videos
  ```

### Step 4: Start Backend
```bash
python -m uvicorn backend.main:app --reload --port 8000
```
- [ ] See: `Application startup complete`
- [ ] See: `Uvicorn running on http://127.0.0.1:8000`
- [ ] No errors in output

### Step 5: Test Backend Health
```bash
# In another terminal or browser
curl http://localhost:8000/health
```
- [ ] Returns: `{"status":"healthy","models_loaded":true}`

---

## 📱 Frontend Setup (Terminal 2)

### Step 1: Install Packages
```bash
cd frontend
npm install
```
- [ ] Command completes successfully
- [ ] See: `added X packages`
- [ ] No error messages

### Step 2: Start Frontend
```bash
npm run dev
```
- [ ] See: `VITE v... ready in ... ms`
- [ ] See: `Local: http://localhost:5173/`
- [ ] Ready message shown

### Step 3: Open in Browser
- [ ] Go to: `http://localhost:5173`
- [ ] Page loads without errors
- [ ] See: "AI Interview Evaluator" title
- [ ] See: Input form for Role, Question, Answer

---

## 🎬 Test Video Generation (Terminal 1 or 2)

### Via Frontend UI
```
1. Open: http://localhost:5173
2. Fill:
   - Role: "Backend Engineer"
   - Question: "Explain microservices"
   - Answer: "I would use Docker and Kubernetes..."
3. Click: "Submit"
4. Wait: Evaluation completes (~2 sec)
5. See: Score 7.5-8.5, strengths, weaknesses
6. Click: "View Avatar Response"
7. Click: "Generate Avatar Video"
8. Watch: Progress bar fills (0% → 100%)
9. See: Video player appears
10. Play: Click video player or fullscreen
11. Download: Click "Download" button
```

**Checklist:**
- [ ] Form submits without errors
- [ ] Evaluation shows score
- [ ] Modal pops up
- [ ] "Generate" button works
- [ ] Progress updates
- [ ] Video appears in player
- [ ] Can play video
- [ ] Download completes

### Via Backend API
```bash
# Terminal command
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Excellent work! Keep practicing."}' | jq .

# Should see JSON response with video_id
```

**Checklist:**
- [ ] Command exits with code 0
- [ ] Response has "success": true
- [ ] Response has "video_id"
- [ ] Response has "video_path"

---

## 📁 File Generation Verification

### Check Output Files
```bash
ls -lah backend/outputs/videos/
```

**Should see:**
- [ ] `avatar_XXXXXXXXXX_audio.wav` (speech file)
- [ ] `avatar_XXXXXXXXXX_animated.mp4` (animation)
- [ ] `avatar_XXXXXXXXXX_final.mp4` (final video)

### Download & Play Locally
```bash
# Download
curl "http://localhost:8000/video/avatar_XXXXXXXXXX" \
  -o my_video.mp4

# Play
open my_video.mp4    # macOS
start my_video.mp4   # Windows
vlc my_video.mp4     # Linux
```

**Checklist:**
- [ ] File downloads successfully
- [ ] File size > 100KB
- [ ] Video player opens
- [ ] Video shows content (avatar face)
- [ ] Audio plays (TTS) ✓ or silence (placeholder)

---

## 🔄 Full Integration Test

### Complete User Journey

```
┌─────────────────────────────────────────────────────────┐
│ 1. Frontend User Flow                                   │
├─────────────────────────────────────────────────────────┤
│ [ ] Open http://localhost:5173                          │
│ [ ] See "AI Interview Evaluator" title                  │
│ [ ] Fill Role field                                      │
│ [ ] Fill Question field                                  │
│ [ ] Fill Answer field                                    │
│ [ ] Click "Submit" button                               │
│ ✓ RESULT: Evaluation score appears                      │
└─────────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────────┐
│ 2. Evaluation Display                                   │
├─────────────────────────────────────────────────────────┤
│ [ ] Score shown (e.g., 8.5/10)                          │
│ [ ] Strengths displayed                                  │
│ [ ] Weaknesses displayed                                 │
│ [ ] AI detection % shown                                │
│ [ ] "View Avatar Response" button visible               │
│ ✓ Button ready to click                                 │
└─────────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────────┐
│ 3. Avatar Modal                                         │
├─────────────────────────────────────────────────────────┤
│ [ ] Modal opens (center of screen)                       │
│ [ ] "Generate Avatar Video" button visible              │
│ [ ] Feedback text shown                                  │
│ [ ] Close button (X) works                              │
│ ✓ Ready to generate                                     │
└─────────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────────┐
│ 4. Video Generation                                     │
├─────────────────────────────────────────────────────────┤
│ [ ] Click "Generate Avatar Video"                       │
│ [ ] Progress bar appears                                │
│ [ ] Shows: "Generating avatar video..."                 │
│ [ ] Wait: ~10 seconds (test) or longer                  │
│ [ ] Progress bar completes to 100%                      │
│ ✓ Video generated                                       │
└─────────────────────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────────────────────┐
│ 5. Video Playback                                       │
├─────────────────────────────────────────────────────────┤
│ [ ] Video player appears                                │
│ [ ] Video has square aspect ratio                       │
│ [ ] Play/pause controls visible                         │
│ [ ] "Play Fullscreen" button works                       │
│ [ ] "Download" button works                             │
│ [ ] "Generate Again" button works                       │
│ ✓ COMPLETE! 🎉                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 📊 API Testing Checklist

### Endpoint: Health Check
```bash
curl http://localhost:8000/health
```
- [ ] Status: 200
- [ ] Response: `{"status":"healthy","models_loaded":true}`

### Endpoint: Generate Video
```bash
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Great job!"}'
```
- [ ] Status: 200
- [ ] Has `video_id`
- [ ] Has `video_path`
- [ ] Has `success: true`

### Endpoint: Download Video
```bash
curl -I "http://localhost:8000/video/{video_id}"
```
- [ ] Status: 200
- [ ] Content-Type: `video/mp4`
- [ ] Content-Length: > 100000

### Endpoint: Full Pipeline
```bash
curl -X POST "http://localhost:8000/generate-avatar-video" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Engineer",
    "question": "Test",
    "answer": "This is a test answer with enough characters"
  }'
```
- [ ] Status: 200
- [ ] Has `evaluation` object
- [ ] Has `video` object
- [ ] `evaluation.score` is number
- [ ] `video.success` is true

---

## 🎓 Browser Console Check

Open browser DevTools (F12) and run:

```javascript
// Check backend connection
fetch('http://localhost:8000/health')
  .then(r => r.json())
  .then(d => console.log('Backend:', d))

// Check API URL is available
console.log('API URL:', import.meta.env.VITE_API_URL)

// Check fetch works
fetch('http://localhost:8000/docs')
  .then(r => console.log('Docs available:', r.status === 200))
```

**Checklist:**
- [ ] No CORS errors
- [ ] No 404 errors
- [ ] Backend response shows `{"status":"healthy"...}`
- [ ] API URL is set correctly

---

## ✨ Final Status

When complete, you should see:

Terminal 1 (Backend):
```
INFO:     Application startup complete
INFO:     Uvicorn running on http://127.0.0.1:8000
```

Terminal 2 (Frontend):
```
  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

Browser (at http://localhost:5173):
```
┌─────────────────────────────────┐
│  ✓ AI Interview Evaluator       │
│  ✓ Form loads                   │
│  ✓ Video generation works       │
│  ✓ Video plays in browser       │
│  ✓ Download works               │
└─────────────────────────────────┘
```

---

## 🆘 If Something Goes Wrong

### Backend won't start
```bash
# Check port is not in use
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Try different port
python -m uvicorn backend.main:app --port 8001
```

### Frontend won't load
```bash
# Clear cache
rm -rf node_modules
npm install

# Try different port
npm run dev -- --port 3000
```

### Video won't generate
```bash
# Check avatar exists
ls backend/assets/avatar_face.png

# Check backend logs
# (shown in Terminal 1)

# Recreate avatar
python setup_avatar.py
```

### No sound in video
```bash
# Linux: Install espeak
sudo apt-get install espeak

# macOS: Install espeak
brew install espeak

# Regenerate video
```

---

## 📞 Quick Reference

| What | Where | How |
|------|-------|-----|
| **Frontend** | http://localhost:5173 | Browser |
| **Backend Docs** | http://localhost:8000/docs | Browser |
| **API Health** | http://localhost:8000/health | curl |
| **Video Output** | backend/outputs/videos/ | File system |
| **Backend Logs** | Terminal 1 | Output |
| **Frontend Logs** | Terminal 2 | Output |

---

## 🎯 Success Indicators

✅ Everything is set up when you see:

1. **Frontend loads**: Page shows form at http://localhost:5173
2. **Backend running**: Terminal shows "Application startup complete"
3. **Form submits**: Evaluation returns score instantly
4. **Video generates**: Progress bar appears and completes
5. **Video plays**: Embedded player shows video
6. **Download works**: File saves to downloads folder
7. **Files exist**: Videos appear in `backend/outputs/videos/`

---

**You're ready to generate avatar videos! 🚀** 

Start at: **`http://localhost:5173`** ✨
