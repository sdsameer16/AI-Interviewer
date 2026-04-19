# 🎬 See Your Output - Complete Visual Guide

**View generated avatar videos in 3 different ways**

---

## 🎨 VIEW 1: Frontend UI (Interactive, Easiest)

### Start Here! 👇

**Browser: `http://localhost:5173`**

### Step-by-Step with Screenshots (Text Descriptions)

#### Step 1: Interview Evaluator Page
```
┌────────────────────────────────────────────────────────────┐
│                                                            │
│              AI Interview Evaluator                        │
│         Get instant feedback on your technical            │
│              interview responses                           │
│                                                            │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Role:      [Backend Engineer        ▼]                 │
│  Question:  [Explain microservices   ]                 │
│  Answer:    [I would use Docker...   ]                 │
│                                                            │
│            [Submit Evaluation]                            │
│                                                            │
│  Or Use Voice Input                                       │
│  [🎤 Click to record]                                    │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**What to do:** Fill in all three fields and click Submit

---

#### Step 2: Evaluation Results Appear
```
┌────────────────────────────────────────────────────────────┐
│  ← New Evaluation                                          │
├────────────────────────────────────────────────────────────┤
│                                                            │
│                   Your Score: 8.5/10                      │
│                                                            │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Question Preview          Your Answer Preview            │
│  ┌─────────────────┐     ┌─────────────────┐             │
│  │ Explain         │     │ I built a       │             │
│  │ microservices   │     │ microservices   │             │
│  │ architecture    │     │ system that...  │             │
│  └─────────────────┘     └─────────────────┘             │
│                                                            │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  ✓ Strengths               ✗ Areas to Improve           │
│  ┌─────────────┐           ┌─────────────┐              │
│  │ Clear       │           │ Could discuss│              │
│  │ technical   │           │ scalability  │              │
│  │ knowledge   │           │ challenges   │              │
│  └─────────────┘           └─────────────┘              │
│                                                            │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  AI Detection Analysis                                    │
│  AI-Generated: 15% ✓ (Natural response)                  │
│                                                            │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Get Personalized Feedback                               │
│  See an AI avatar provide real-time feedback             │
│                                                            │
│    [🎬 View Avatar Response]                             │
│                                                            │
│  [Evaluate Another]                                       │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**What to do:** Click the purple "View Avatar Response" button

---

#### Step 3: Video Modal Opens
```
┌────────────────────────────────────────────────────────────┐
│  X  🎬 Avatar Feedback Video                       X    │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Your Score: 8.5/10                                    │
│  "Your answer shows clear technical knowledge but      │
│   could improve on scalability..."                      │
│                                                            │
│           [Generate Avatar Video]                        │
│                                                            │
│  ⏱️ Processing time: ~10s (test) or 2-5min             │
│                                                            │
│  💡 How it works:                                       │
│  • AI converts your feedback to speech                  │
│  • Avatar face animates with expressions               │
│  • Lip-sync is refined for realism                      │
│  • MP4 video is generated                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**What to do:** Click "Generate Avatar Video"

---

#### Step 4: Generation in Progress
```
┌────────────────────────────────────────────────────────────┐
│  X  🎬 Avatar Feedback Video                       X    │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  🎬 Generating...                                       │
│  [████████░░░░░░░░░░] 45%                              │
│                                                            │
│  ⏱️ Processing time: ~10s (test) or 2-5min            │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Wait here:** Progress bar fills from 0% to 100%

---

#### Step 5: Video Ready & Playing
```
┌────────────────────────────────────────────────────────────┐
│  X  🎬 Avatar Feedback Video                       X    │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  ✓ Video Ready!                                         │
│                                                            │
│  ┌──────────────────────────────────────┐              │
│  │                                      │              │
│  │    🎭 Avatar Face (Animated)         │              │
│  │    • Speaking with natural voice     │              │
│  │    • Facial expressions changing     │              │
│  │    • Lips synchronized with audio    │              │
│  │                                      │              │
│  │    [►] [Sound Icon] [Full Screen]   │              │
│  │                                      │              │
│  └──────────────────────────────────────┘              │
│                                                            │
│  Video ID: avatar_1234567890                           │
│  Status: ✓ Ready                                       │
│                                                            │
│  [Play Fullscreen] [Download] [Generate Again]        │
│                                                            │
│  💡 How it works:                                       │
│  • AI converts your feedback to speech                  │
│  • Avatar face animates with expressions               │
│  • Lip-sync is refined for realism                      │
│  • MP4 video is generated and ready                     │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**What you can do:**
- **Play Fullscreen** - Watch video in full screen
- **Download** - Save MP4 to your downloads folder
- **Generate Again** - Create a new video with same feedback

---

## 🖥️ VIEW 2: Backend API (Developer-Friendly)

### Browser: `http://localhost:8000/docs`

#### Interactive Swagger UI

```
┌────────────────────────────────────────────────────────────┐
│  FastAPI Swagger UI                                      │
│  http://localhost:8000/docs                              │
├────────────────────────────────────────────────────────────┤
│                                                            │
│  Servers: http://localhost:8000                          │
│                                                            │
│  Endpoints:                                              │
│  ├─ GET    /health                                       │
│  ├─ POST   /evaluate                                     │
│  ├─ POST   /avatar-script                               │
│  ├─ POST   /generate-avatar-video          ← NEW!       │
│  ├─ POST   /video/generate                  ← NEW!       │
│  ├─ GET    /video/{video_id}                ← NEW!       │
│  └─ POST   /video/{video_id}/cleanup        ← NEW!       │
│                                                            │
├────────────────────────────────────────────────────────────┤
│  POST /video/generate                                    │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    │
│  Generate avatar video from text                         │
│                                                            │
│  [Try it out]  [Cancel]                                  │
│                                                            │
│  Request body:                                           │
│  {                                                       │
│    "text": "Great work on your response!",              │
│    "video_id": "test_01"  (optional)                    │
│  }                                                       │
│                                                            │
│  [Execute]                                               │
│                                                            │
│  Response 200:                                           │
│  {                                                       │
│    "success": true,                                     │
│    "video_id": "test_01",                               │
│    "video_path": "/outputs/videos/avatar_test_01..",    │
│    "message": "Video generated successfully"            │
│  }                                                       │
│                                                            │
│  [Download]                                              │
│                                                            │
└────────────────────────────────────────────────────────────┘
```

**Steps in Swagger:**
1. Find `POST /video/generate`
2. Click "Try it out"
3. Enter feedback text in request body
4. Click "Execute"
5. Scroll down to see response
6. Copy video_id from response
7. Visit: `http://localhost:8000/video/{video_id}`

---

### Terminal / cURL

```bash
# 1. Generate video
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Excellent work on the system design!"}' | jq .

# Output:
# {
#   "success": true,
#   "video_id": "avatar_1234567890",
#   "video_path": "/outputs/videos/avatar_1234567890_final.mp4",
#   "message": "Video generated successfully"
# }

# 2. Copy the video_id (avatar_1234567890)

# 3. Download video
curl "http://localhost:8000/video/avatar_1234567890" \
  -o interview_feedback.mp4

# 4. View file
ls -lh interview_feedback.mp4

# 5. Play video (Mac/Linux/Windows)
open interview_feedback.mp4    # macOS
mpv interview_feedback.mp4     # Linux
start interview_feedback.mp4   # Windows
```

---

### Python Script

```python
import requests
from pathlib import Path

# Configuration
API_URL = "http://localhost:8000"
FEEDBACK = """Great job on your distributed system design! 
Your understanding of CAP theorem is solid.
Work on discussing trade-offs between consistency and availability."""

# Step 1: Generate video
print("🎬 Generating video...")
response = requests.post(
    f"{API_URL}/video/generate",
    json={"text": FEEDBACK}
)

result = response.json()
if not result['success']:
    print(f"Error: {result}")
    exit(1)

video_id = result['video_id']
print(f"✓ Video ID: {video_id}")

# Step 2: Download video
print("📥 Downloading...")
video_response = requests.get(f"{API_URL}/video/{video_id}")
output_path = Path(f"{video_id}.mp4")
output_path.write_bytes(video_response.content)

# Step 3: Display info
file_size_mb = output_path.stat().st_size / (1024 * 1024)
print(f"✓ Saved to: {output_path}")
print(f"✓ Size: {file_size_mb:.1f} MB")
print(f"✓ Open in video player to view")
```

---

## 📁 VIEW 3: Direct File Access

### File System

```bash
# List all generated videos
ls -lah backend/outputs/videos/

# Output:
# drwxr-xr-x avatar_1234567890_audio.wav         123 KB
# -rw-r--r-- avatar_1234567890_animated.mp4      2.5 MB
# -rw-r--r-- avatar_1234567890_final.mp4         5.2 MB  ← Use this!

# View a specific video stats
file backend/outputs/videos/avatar_1234567890_final.mp4
# Output: H.264 video stream, MP4 format, 1080x1080, 25 fps

# Play directly
open backend/outputs/videos/avatar_1234567890_final.mp4
```

**File Breakdown:**
- `*_audio.wav` - TTS generated speech
- `*_animated.mp4` - SadTalker output (face animation)
- `*_final.mp4` - **FINAL VIDEO** ← The one you want!

---

## 📊 Comparison Table

| Feature | Frontend UI | Backend API | File System |
|---------|-------------|-------------|-------------|
| **Access** | Browser | Terminal/Code | Filesystem |
| **User-Friendly** | ✅ Very | ⚠️ Developer | ❌ Technical |
| **Video Player** | ✅ Built-in | ❌ Download only | ❌ Download only |
| **Download** | ✅ One-click | ✅ Terminal | ✅ Direct copy |
| **Batch Process** | ❌ One at a time | ✅ Multiple | ✅ Multiple |
| **Automation** | ❌ Manual | ✅ Scripts | ✅ Custom |
| **Real-time Status** | ✅ Progress bar | ⚠️ Text results | ❌ No feedback |
| **Best For** | End users | Developers | Advanced users |

---

## 🎯 Quick Decision Tree

```
Want to view a video?
│
├─→ For a demo or end user?
│   ├─→ Use FRONTEND UI
│   │   Browser: http://localhost:5173
│   │   ✓ Beautiful, interactive, easy
│
├─→ For testing/development?
│   ├─→ Use BACKEND API
│   │   Browser: http://localhost:8000/docs
│   │   OR Terminal: curl commands
│   │   ✓ Programmatic, scriptable
│
├─→ For batch processing 100+ videos?
│   ├─→ Use BACKEND API
│   │   ✓ Write Python/Bash script
│   │   ✓ Loop and generate automatically
│
└─→ Want direct file access?
    └─→ Use FILE SYSTEM
        ✓ Direct from: backend/outputs/videos/
```

---

## 🚀 Quick Start Commands

### Just Want to See It Work?

```bash
# Terminal 1 - Backend
cd backend && python -m uvicorn backend.main:app --reload

# Terminal 2 - Frontend  
cd frontend && npm run dev

# Browser
http://localhost:5173

# Fill form → Submit → View Avatar Response → Generate → Done!
```

### Want to Test the API?

```bash
# Terminal
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Excellent work!"}' | jq '.video_id'

# Output: avatar_1234567890

# Visit in browser or download:
curl "http://localhost:8000/video/avatar_1234567890" \
  -o my_video.mp4
```

---

## ✨ What You'll See

### Frontend Video Modal
- 🎭 Animated avatar face
- 🎤 Speaking with natural voice
- 💋 Lips moving in sync with audio
- ⏱️ Variable duration (30-60 seconds typical)
- ✓ Professional appearance

### Backend API Response
```json
{
  "success": true,
  "video_id": "avatar_1234567890",
  "video_path": "/outputs/videos/avatar_1234567890_final.mp4",
  "message": "Video generated successfully"
}
```

### Downloaded MP4 File
- Video codec: H.264
- Audio codec: MP3/AAC  
- Resolution: 1080x1080 pixels
- Frame rate: 25 fps
- Size: 5-10 MB
- Duration: 30-60 seconds
- **Ready to play in any video player!**

---

## 🎓 Pro Tips

1. **Frontend is easiest** - Start here if unsure
2. **API is most flexible** - Use for integration
3. **Files are permanent** - Access later from filesystem
4. **Generate once, use many times** - Videos stay in outputs folder
5. **Download and share** - Share video with candidates
6. **Use in presentations** - Show avatar feedback videos

---

**Choose your preferred viewing method and get started!** 🚀

**Quick links:**
- 🎨 Frontend: http://localhost:5173
- 🔧 API Docs: http://localhost:8000/docs
- 📁 Files: backend/outputs/videos/
