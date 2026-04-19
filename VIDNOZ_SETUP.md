# 🎬 Vidnoz Avatar Integration Guide

This guide explains how to integrate Vidnoz for generating personalized video responses.

## What is Vidnoz?

Vidnoz is an AI video platform that allows you to create personalized video messages using AI avatars. In this project, we use it to generate personalized feedback videos for interview evaluations.

## Setup Steps

### 1. Create Vidnoz Account

1. Go to [Vidnoz Website](https://www.vidnoz.com)
2. Sign up for an account (free tier available)
3. Complete email verification

### 2. Get API Credentials

1. Log in to Vidnoz dashboard
2. Navigate to Settings → API
3. Create new API token
4. Copy your API Key
5. Note your Avatar ID (or create a custom avatar)

### 3. Configure Backend

Update `backend/.env`:

```env
VIDNOZ_API_KEY=your_api_key_here
VIDNOZ_AVATAR_ID=your_avatar_id_here
```

### 4. Test Integration

```bash
# Run backend
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn main:app --reload

# Test endpoint
curl -X POST http://localhost:8000/avatar-script \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Backend Engineer",
    "question": "How do you scale databases?",
    "answer": "I use sharding and caching strategies..."
  }'
```

### 5. Enable in Frontend

Update `frontend/.env`:

```env
VITE_VIDNOZ_ENABLED=true
```

## API Integration Code

### Backend Implementation

```python
# backend/ml/vidnoz.py
import requests
from config import settings

class VidnozClient:
    def __init__(self):
        self.api_key = settings.VIDNOZ_API_KEY
        self.avatar_id = settings.VIDNOZ_AVATAR_ID
        self.base_url = "https://api.vidnoz.com/v1"
    
    def create_video(self, text: str) -> str:
        """Generate video from text"""
        response = requests.post(
            f"{self.base_url}/video/create",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={
                "avatar_id": self.avatar_id,
                "text": text,
                "voice_id": "en-US-Neural2-A"  # Google Cloud voice
            }
        )
        return response.json()["video_url"]
```

### Frontend Integration

```javascript
// frontend/src/components/AvatarResponse.jsx
const generateAvatarVideo = async () => {
  const response = await axios.post(
    `${API_BASE_URL}/avatar-script`,
    {
      role: formData.role,
      question: formData.question,
      answer: formData.answer
    }
  )
  
  setVideoURL(response.data.video_url)
}
```

## Customization Options

### Avatar Selection

Available avatars in Vidnoz:
- Professional avatars
- Casual avatars
- Diverse representations
- Custom avatars (premium)

Change in `backend/config.py`:

```python
VIDNOZ_AVATAR_ID = "your_chosen_avatar_id"
```

### Voice Settings

Supported voices:
- English (US, UK, Indian, Australian)
- Spanish, French, German, Italian, etc.
- Multiple dialects

Configure in video creation:

```python
"voice_id": "en-GB-Neural2-A"  # British English
"voice_speed": 1.0  # 0.5 - 2.0
```

### Video Duration

Adjust in `backend/ml/vidnoz.py`:

```python
"duration": "short"  # short, medium, long
```

## Pricing

**Vidnoz Pricing Tiers:**
- Free: 10 videos/month
- Pro: Unlimited videos ($19/month)
- Enterprise: Custom pricing

**Recommendation for Production:**
Use Pro tier for unlimited video generation.

## Troubleshooting

### API Key Invalid
```bash
# Verify in Vidnoz dashboard
# Check expiration date
# Regenerate if necessary
```

### Video Generation Fails
```
Error: 401 Unauthorized
→ Check API key in .env
→ Verify avatar ID exists

Error: 400 Bad Request
→ Check text length (keep under 500 characters)
→ Verify voice language matches text
```

### Videos Not Showing in Frontend
```javascript
// Check fetch response
console.log('Video URL:', response.data.video_url)

// Verify CORS if on different domain
// Check browser console for errors
```

## Advanced Features

### Batch Video Generation

```python
async def generate_batch_videos(evaluations: List[Dict]):
    """Generate videos for multiple evaluations"""
    client = VidnozClient()
    videos = []
    
    for eval_data in evaluations:
        prompt = eval_data["avatar_prompt"]
        video_url = await client.create_video_async(prompt)
        videos.append(video_url)
    
    return videos
```

### Video Caching

Cache generated videos to reduce API calls:

```python
# backend/ml/vidnoz.py
import hashlib
from datetime import datetime, timedelta

class VideoCache:
    def __init__(self):
        self.cache = {}
    
    def get_or_create(self, prompt: str):
        """Get cached video or generate new"""
        key = hashlib.md5(prompt.encode()).hexdigest()
        
        if key in self.cache:
            cached = self.cache[key]
            if cached["expires"] > datetime.now():
                return cached["url"]
        
        # Generate new video
        video_url = client.create_video(prompt)
        self.cache[key] = {
            "url": video_url,
            "expires": datetime.now() + timedelta(days=30)
        }
        return video_url
```

### Custom Avatar Branding

1. Create custom avatar in Vidnoz studio
2. Add company logo/branding
3. Train on sample videos
4. Use custom avatar ID

```env
VIDNOZ_AVATAR_ID=custom_branded_avatar_001
```

## Migration Guide

### From Mock Videos to Real Videos

**Before (Mock):**
```javascript
// Mock video generation (3-second delay)
```

**After (Real Vidnoz):**
```javascript
// Real video generation via Vidnoz API
```

Steps:
1. Get Vidnoz API credentials
2. Update `.env` files
3. Remove mock video code
4. Enable real API calls
5. Test end-to-end flow

## Monitoring & Analytics

Track video generation success:

```python
# backend/main.py
from docstring import get_metrics

@app.post("/evaluate")
async def evaluate_answer(request: EvaluationRequest):
    # ... evaluation code ...
    
    try:
        client = VidnozClient()
        video_url = client.create_video(avatar_prompt)
        metrics["videos_generated"] += 1
    except Exception as e:
        metrics["video_failures"] += 1
        logger.error(f"Video generation failed: {e}")
    
    return EvaluationResponse(...)
```

## Best Practices

1. **Error Handling**: Gracefully handle video generation failures
2. **Timeouts**: Set reasonable timeouts for video generation
3. **Storage**: Consider storing video URLs in database
4. **Limits**: Implement rate limiting for API calls
5. **Testing**: Test with free tier before going to production

## Support & Resources

- **Vidnoz Docs**: https://api.vidnoz.com/docs
- **API Reference**: https://www.vidnoz.com/api-docs
- **Status Page**: https://status.vidnoz.com
- **Help Center**: https://help.vidnoz.com

---

**Enjoy personalized avatar feedback for your interviews! 🎬**
