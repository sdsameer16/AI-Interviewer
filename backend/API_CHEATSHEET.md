# API Cheat Sheet - SadTalker + Wav2Lip

Quick reference for all available endpoints.

## Base URL
```
http://localhost:8000
```

## Interactive Docs
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 🎤 Endpoints

### 1. Generate Avatar Video from Text Only (Fastest)
```bash
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Great job on your response! Keep working on edge cases.",
    "video_id": "feedback_001"
  }'
```

**Response:**
```json
{
  "success": true,
  "video_id": "feedback_001",
  "video_path": "/path/to/avatar_feedback_001_final.mp4",
  "message": "Video generated successfully"
}
```

---

### 2. Generate Video + Evaluation (Complete Pipeline)
```bash
curl -X POST "http://localhost:8000/generate-avatar-video" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Senior Python Developer",
    "question": "Design a distributed caching layer",
    "answer": "I would use Redis with consistent hashing and a two-tier cache..."
  }'
```

**Response:**
```json
{
  "evaluation": {
    "score": 8.5,
    "strengths": "Clear technical understanding, good architecture knowledge",
    "weakness": "Could improve on cost analysis",
    "ai_probability": 0.15,
    "ai_reason": "Natural flow and personal examples",
    "style_classification": "detailed",
    "avatar_prompt": "Your answer shows clear technical understanding... but could improve on cost analysis..."
  },
  "video": {
    "success": true,
    "video_id": "avatar_1234567890",
    "video_path": "/outputs/videos/avatar_1234567890_final.mp4",
    "message": "Avatar video generated successfully"
  }
}
```

---

### 3. Download Generated Video
```bash
# Via curl
curl "http://localhost:8000/video/feedback_001" \
  -o downloaded_video.mp4

# Via browser
http://localhost:8000/video/feedback_001
```

---

### 4. Clean Up Intermediate Files
```bash
curl -X POST "http://localhost:8000/video/feedback_001/cleanup"
```

**Response:**
```json
{
  "message": "Cleaned up video feedback_001"
}
```

This removes:
- `avatar_feedback_001_audio.wav`
- `avatar_feedback_001_animated.mp4`

Keeps:
- `avatar_feedback_001_final.mp4`

---

### 5. Health Check
```bash
curl "http://localhost:8000/health"
```

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true
}
```

---

### 6. Evaluate Answer Only (Legacy)
```bash
curl -X POST "http://localhost:8000/evaluate" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Backend Engineer",
    "question": "Explain your project architecture",
    "answer": "I built a microservices system with..."
  }'
```

---

### 7. Generate Avatar Script Only (Legacy)
```bash
curl -X POST "http://localhost:8000/avatar-script" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "DevOps Engineer",
    "question": "How do you CI/CD pipelines?",
    "answer": "I use GitHub Actions with..."
  }'
```

---

## 📝 Request/Response Models

### VideoGenerationRequest
```json
{
  "text": "string (required, min 10 chars)",
  "video_id": "string (optional, auto-generated if not provided)"
}
```

### EvaluationRequest
```json
{
  "role": "string (required)",
  "question": "string (required)",
  "answer": "string (required, min 20 chars)"
}
```

### AvatarVideoResponse
```json
{
  "evaluation": {
    "score": "number 0-10",
    "strengths": "string",
    "weakness": "string",
    "ai_probability": "number 0-1",
    "ai_reason": "string",
    "style_classification": "string",
    "avatar_prompt": "string"
  },
  "video": {
    "success": "boolean",
    "video_id": "string",
    "video_path": "string",
    "message": "string"
  }
}
```

---

## 🐍 Python Client Examples

### Generate Video with Evaluation
```python
import requests

response = requests.post(
    "http://localhost:8000/generate-avatar-video",
    json={
        "role": "Frontend Developer",
        "question": "Explain React optimization techniques",
        "answer": "I use memoization, lazy loading, and code splitting..."
    }
)

result = response.json()
video_id = result['video']['video_id']
print(f"Video: {video_id}")
print(f"Score: {result['evaluation']['score']}")
```

### Download Video
```python
import requests

response = requests.get("http://localhost:8000/video/avatar_1234567890")
with open("feedback_video.mp4", "wb") as f:
    f.write(response.content)
```

### Batch Generate Videos
```python
import requests
import time

feedbacks = [
    "Excellent response! Keep working on complexity analysis.",
    "Good technical foundation. Study design patterns more.",
    "Strong architectural thinking. Practice communication."
]

video_ids = []
for i, feedback in enumerate(feedbacks):
    response = requests.post(
        "http://localhost:8000/video/generate",
        json={"text": feedback, "video_id": f"batch_{i}"}
    )
    video_ids.append(response.json()['video_id'])
    time.sleep(2)  # Avoid overwhelming CPU

for vid in video_ids:
    print(f"Generated: {vid}")
```

---

## 📊 Common Workflows

### Workflow 1: Quick Feedback Video
```bash
# 1. Generate video from feedback text
VIDEO_RESPONSE=$(curl -s -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Great work!"}')

VIDEO_ID=$(echo $VIDEO_RESPONSE | jq -r '.video_id')

# 2. Download
curl "http://localhost:8000/video/$VIDEO_ID" -o feedback.mp4

# 3. View
open feedback.mp4  # macOS
```

### Workflow 2: Full Interview Evaluation
```bash
# 1. Evaluate and generate video in one call
curl -X POST "http://localhost:8000/generate-avatar-video" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Engineer",
    "question": "Tell me about yourself",
    "answer": "I am an experienced developer..."
  }' > result.json

# 2. Extract paths
EVAL_SCORE=$(jq -r '.evaluation.score' result.json)
VIDEO_PATH=$(jq -r '.video.video_path' result.json)

# 3. Process results
echo "Score: $EVAL_SCORE"
echo "Video: $VIDEO_PATH"
```

### Workflow 3: Cleanup After Download
```bash
# 1. Get video ID
VIDEO_ID="avatar_1234567890"

# 2. Download
curl "http://localhost:8000/video/$VIDEO_ID" -o video.mp4

# 3. Cleanup intermediate files
curl -X POST "http://localhost:8000/video/$VIDEO_ID/cleanup"
```

---

## ⚡ Performance Tips

### For Faster Response Times
```bash
# Use shorter feedback text
# Instead of 500+ chars, use < 200 chars

# Good
"Great job! Keep practicing algorithms."

# Slower
"Your response demonstrates strong understanding of object-oriented principles..."
```

### Parallel Processing
```python
from concurrent.futures import ThreadPoolExecutor
import requests

def generate_video(text, vid_id):
    return requests.post(
        "http://localhost:8000/video/generate",
        json={"text": text, "video_id": vid_id}
    )

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [
        executor.submit(generate_video, text, f"vid_{i}")
        for i, text in enumerate(feedbacks)
    ]
    results = [f.result() for f in futures]
```

---

## 🔍 Debugging

### Check if Server is Running
```bash
curl -s "http://localhost:8000/health" | jq
```

### View Server Logs
```bash
# If running with --reload
# Check terminal output

# Or redirect to file
python -m uvicorn backend.main:app > server.log 2>&1
tail -f server.log
```

### Check Video Output Location
```bash
# List all generated videos
ls -lah backend/outputs/videos/

# Check specific video
file backend/outputs/videos/avatar_1234567890_final.mp4
```

### Test Audio Generation
```bash
# Generate and check audio file
curl -X POST "http://localhost:8000/video/generate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Test audio", "video_id": "test"}' \
  -s | jq -r '.video_path'

# Listen to generated audio
# Check backend/outputs/videos/test_audio.wav
```

---

## 🚨 Error Responses

### 400 Bad Request
```json
{
  "detail": "Text must be at least 10 characters"
}
```
**Solution:** Increase text length

### 404 Not Found
```json
{
  "detail": "Video not found: nonexistent_id"
}
```
**Solution:** Check video_id exists (list `outputs/videos/`)

### 500 Server Error
```json
{
  "detail": "Video generation failed: [error message]"
}
```
**Solution:** Check server logs, ensure avatar image exists

### 503 Service Unavailable
```json
{
  "detail": "Avatar video generation not available"
}
```
**Solution:** Run `python setup_avatar.py` to create avatar

---

## 📞 Help

- View all endpoints: `http://localhost:8000/docs`
- See examples: `http://localhost:8000/redoc`
- Check setup: `cat QUICKSTART.md`
- Full docs: `cat IMPLEMENTATION_SUMMARY.md`
