# Frontend + Backend Integration Guide

## 🎯 See Video Output in 2 Ways

### Way 1️⃣: Frontend UI (Recommended)

**Best for: End Users, Team Demos, Interviews**

#### What You See:
```
┌─────────────────────────────────────────────────────────────┐
│                  AI Interview Evaluator                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Role:     [Backend Engineer            ▼]               │
│  Question: [Explain microservices       ]               │
│  Answer:   [I would use Docker...       ]               │
│                                                             │
│            [Submit Evaluation]                             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
              ↓
   [EVALUATION RESULTS]
   ┌─────────────────────────────────────────────────────────────┐
   │ Your Score: 8.5/10                                         │
   │                                                             │
   │ ✓ Strengths: Clear technical understanding...            │
   │ ✗ Areas to Improve: Could improve on cost analysis...   │
   │                                                             │
   │ AI Detection: 15% AI-Generated                           │
   │                                                             │
   │  [View Avatar Response]  [Evaluate Another]             │
   └─────────────────────────────────────────────────────────────┘
              ↓
   [AVATAR VIDEO MODAL - Opens in center of screen]
   ┌─────────────────────────────────────────────────────────────┐
   │  X  🎬 Avatar Feedback Video                         X   │
   ├─────────────────────────────────────────────────────────────┤
   │                                                             │
   │  Your Score: 8.5/10                                     │
   │  Feedback: "Your answer shows clear technical           │
   │            understanding..."                             │
   │                                                             │
   │  [Generate Avatar Video]                                │
   │                                                             │
   └─────────────────────────────────────────────────────────────┘
              ↓ (Click Generate)
   ┌─────────────────────────────────────────────────────────────┐
   │  🎬 Creating...  [████████░░░░░░░] 50%                    │
   │  ⏱️  Processing time: ~10s (test) or 2-5min (full)         │
   └─────────────────────────────────────────────────────────────┘
              ↓ (Wait for completion)
   ┌─────────────────────────────────────────────────────────────┐
   │  ✓ Video Ready!                                          │
   │                                                             │
   │  ┌─────────────────────────────────────────────┐         │
   │  │      🎬 Video Player (1:1 aspect)          │         │
   │  │                                             │         │
   │  │      [Avatar Face]                          │         │
   │  │      (animated, speaking, with lip-sync)    │         │
   │  │                                             │         │
   │  │    [►] [Sound] [Full Screen]                │         │
   │  └─────────────────────────────────────────────┘         │
   │                                                             │
   │  Video ID: avatar_1234567890                            │
   │  Status:   ✓ Ready                                       │
   │                                                             │
   │  [Play Fullscreen]  [Download]  [Generate Again]       │
   │                                                             │
   └─────────────────────────────────────────────────────────────┘
```

#### Steps to View:
1. Open: `http://localhost:5173`
2. Fill in Role, Question, Answer
3. Click "Submit"
4. See Score → Click "View Avatar Response"
5. Click "Generate Avatar Video"
6. Watch video in embedded player
7. Click "Download" to save

---

### Way 2️⃣: Backend API (For Developers)

**Best for: Developers, Testing, Integration, Batch Processing**

#### Option A: Web Browser
```
1. Go to: http://localhost:8000/docs
2. Find: POST /video/generate
3. Click "Try it out"
4. Enter: {"text": "Great job!"}
5. Click "Execute"
6. Get response: {"video_id": "test_123", ...}
7. Visit: http://localhost:8000/video/test_123
8. Video plays in browser or downloads
```

#### Option B: Terminal / cURL
```bash
# Terminal commands to generate and download video

# 1. Generate video
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Excellent work on your interview!"}' \
  > response.json

# 2. Extract video_id from response
cat response.json | jq -r '.video_id'
# Output: avatar_1234567890

# 3. Download video file
curl "http://localhost:8000/video/avatar_1234567890" \
  -o interview_feedback.mp4

# 4. View file
ls -lh interview_feedback.mp4
# Output: -rw-r--r-- 1 user staff 5.2M ...

# 5. Play video
open interview_feedback.mp4    # macOS
start interview_feedback.mp4   # Windows
mpv interview_feedback.mp4     # Linux
```

#### Option C: Python Script
```python
import requests
import json
from pathlib import Path

# Configuration
API_URL = "http://localhost:8000"
FEEDBACK_TEXT = "Excellent technical understanding! Work on edge cases."

# Step 1: Generate video
print("📹 Generating video...")
response = requests.post(
    f"{API_URL}/video/generate",
    json={"text": FEEDBACK_TEXT}
)
result = response.json()

if not result.get('success'):
    print(f"❌ Error: {result}")
    exit(1)

video_id = result['video_id']
print(f"✓ Video ID: {video_id}")

# Step 2: Download video
print(f"📥 Downloading video...")
video_response = requests.get(f"{API_URL}/video/{video_id}")

# Save to file
output_path = Path(f"{video_id}.mp4")
output_path.write_bytes(video_response.content)

print(f"✓ Downloaded to: {output_path}")
print(f"✓ Size: {output_path.stat().st_size / (1024*1024):.1f} MB")

# Step 3: View file info
import subprocess
subprocess.run(["ls", "-lh", str(output_path)])
```

#### Option D: Full Evaluation Pipeline
```bash
# Complete evaluation + video in one call

curl -X POST "http://localhost:8000/generate-avatar-video" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Senior Backend Engineer",
    "question": "Design a distributed cache",
    "answer": "I would implement Redis with..."
  }' | jq .

# Response includes:
# - Evaluation score
# - Strengths & weaknesses
# - AI detection analysis
# - Video ID
# - Video path
```

---

## 🎬 Where Files Are Generated

### Backend Output Directory:
```bash
backend/outputs/videos/
├─ avatar_1234567890_audio.wav         (TTS speech)
├─ avatar_1234567890_animated.mp4      (SadTalker output)
└─ avatar_1234567890_final.mp4         ✓ (FINAL - Ready to use)
```

### Access File:
```bash
# Option 1: Download via API
curl http://localhost:8000/video/avatar_1234567890 -o video.mp4

# Option 2: Access directly from filesystem
cat backend/outputs/videos/avatar_1234567890_final.mp4 > video.mp4

# Option 3: Via browser
http://localhost:8000/video/avatar_1234567890
```

---

## 📊 Comparison Table

| Feature | Frontend UI | Backend API |
|---------|-------------|-------------|
| **User-Friendly** | ✅ Yes | ⚠️ Developer-only |
| **Interactive** | ✅ Full UI | ❌ No UI |
| **Video Preview** | ✅ In-browser | ⚠️ Download only |
| **Download** | ✅ One-click | ✅ Terminal |
| **Evaluation** | ✅ Shown | ⚠️ Optional |
| **Batch Processing** | ❌ One at a time | ✅ Easy script |
| **Integration** | ✅ Web app | ✅ API calls |
| **Setup Complexity** | ⭐⭐ 2 terminals | ⭐ 1 terminal |

---

## 🚀 Quick Comparison

### Use Frontend When:
- ✨ Demoing to stakeholders
- 🎓 Training candidates
- 👥 Single user experience
- 📱 Web-based workflow
- 🎯 Non-technical users

### Use Backend API When:
- 🔧 Testing/debugging
- 📊 Batch processing 100+ videos
- 🤖 Integrating into another app
- ⚡ Automating workflows
- 👨‍💻 Developer/technical task

---

## 📋 Setup Checklist

### Prerequisites ✓
- [ ] Python 3.10+ installed
- [ ] Node.js 16+ installed
- [ ] Git (optional)

### Backend Setup ✓
- [ ] Run: `cd backend && pip install -r requirements.txt`
- [ ] Run: `python setup_avatar.py`
- [ ] Check: `ls backend/assets/avatar_face.png`
- [ ] Start: `python -m uvicorn backend.main:app --reload`
- [ ] Verify: `curl http://localhost:8000/health`

### Frontend Setup ✓
- [ ] Run: `cd frontend && npm install`
- [ ] Start: `npm run dev`
- [ ] Open: `http://localhost:5173`
- [ ] Verify: Page loads without errors

### Test Everything ✓
- [ ] Submit form on frontend
- [ ] See evaluation results
- [ ] Click "View Avatar Response"
- [ ] Generate video
- [ ] Video plays in modal
- [ ] Download works
- [ ] Check `backend/outputs/videos/`

---

## 🎓 Example Scenarios

### Scenario 1: Interview Candidate Reviews Feedback
```
1. Candidate completes interview on frontend
2. Sees evaluation score → 7.5/10
3. Clicks "View Avatar Response"
4. Avatar generates personalized feedback
5. Candidate watches video, gets actionable insights
6. Downloads video for personal review
```

### Scenario 2: Batch Process Feedback Videos
```bash
#!/bin/bash
# Generate 10 feedback videos from a text file

while IFS= read -r feedback_text; do
  VIDEO_ID="feedback_$(date +%s)"
  
  curl -X POST "http://localhost:8000/video/generate" \
    -d "{\"text\": \"$feedback_text\", \"video_id\": \"$VIDEO_ID\"}"
  
  # Download immediately
  curl "http://localhost:8000/video/$VIDEO_ID" \
    -o "videos/$VIDEO_ID.mp4"
  
  echo "✓ Generated: $VIDEO_ID"
done < feedback_texts.txt

echo "✓ All videos generated and downloaded"
```

### Scenario 3: Web App Integration
```javascript
// React component using avatar video
async function generateFeedback(evaluationScore, strengths) {
  const response = await fetch('http://localhost:8000/video/generate', {
    method: 'POST',
    body: JSON.stringify({
      text: `Score: ${evaluationScore}. Strengths: ${strengths}`,
      video_id: `eval_${Date.now()}`
    })
  });
  
  const { video_id } = await response.json();
  return {
    videoUrl: `http://localhost:8000/video/${video_id}`,
    videoId: video_id
  };
}
```

---

## 🆘 Troubleshooting

### Frontend not connecting to backend?
```bash
# Check backend is running
curl http://localhost:8000/health

# Check frontend .env (if exists)
cat frontend/.env

# Should have:
# VITE_API_URL=http://localhost:8000
```

### Video not generating?
```bash
# Check avatar image exists
ls backend/assets/avatar_face.png

# Check outputs directory exists
ls backend/outputs/videos/

# Check backend logs for errors
# (shown in Terminal running uvicorn)
```

### Video plays but no sound?
```bash
# On Linux, install espeak
sudo apt-get install espeak

# On macOS with Homebrew
brew install espeak

# Regenerate video
```

---

## 📚 Full Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Setup guide (detailed)
- **[API_CHEATSHEET.md](API_CHEATSHEET.md)** - API endpoints reference
- **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Project overview
- **[PRODUCTION_MODELS.md](PRODUCTION_MODELS.md)** - Full model setup

---

**You're all set! Choose your preferred viewing method and get started** 🚀
