# SadTalker + Wav2Lip Integration Setup

## Overview

This backend now uses **SadTalker** for facial animation and **Wav2Lip** for lip-sync refinement instead of VIDNOZ API.

### Pipeline Architecture

```
Text Feedback (from evaluation)
    ↓
[TTS Generator] → Speech Audio
    ↓
[SadTalker] (Face + Motion + Expression) → Animated Video
    ↓
[Wav2Lip] (Lip-sync Refinement) → Final Video
```

## Components

- **TTS Generator** (`tts_generator.py`): Converts text to speech using pyttsx3
- **SadTalker** (`sadtalker_generator.py`): Creates facial animations from audio
- **Wav2Lip** (`wav2lip_processor.py`): Refines lip-sync accuracy  
- **Avatar Pipeline** (`avatar_pipeline.py`): Orchestrates the complete pipeline

## Setup Instructions

### 1. Install Core Dependencies

```bash
cd backend
pip install -r requirements.txt
```

Dependencies added:
- `pyttsx3` - Text-to-speech engine (cross-platform)
- `opencv-python` - Video processing
- `librosa` - Audio processing
- `Pillow` - Image processing
- `mediapy` - Media utilities

### 2. Prepare Avatar Face Image

Place a clear, front-facing portrait image at:
```
backend/assets/avatar_face.png
```

**Image Requirements:**
- Format: PNG, JPG, or similar
- Resolution: Minimum 512x512 pixels
- Face: Front-facing, clear, well-lit
- Background: Preferably simple/uniform
- Size: ~2-5 MB

### 3. Full SadTalker Setup (Optional but Recommended)

For production-quality videos, install the full SadTalker model:

```bash
# Clone SadTalker repository
git clone https://github.com/OpenTalker/SadTalker.git
cd SadTalker
pip install -r requirements.txt

# Download model weights
python download_models.py
```

Then update `backend/ml/sadtalker_generator.py` to use the full model.

### 4. Full Wav2Lip Setup (Optional but Recommended)

For high-quality lip-sync:

```bash
# Clone Wav2Lip repository
git clone https://github.com/Rudrabha/Wav2Lip.git
cd Wav2Lip
pip install -r requirements.txt

# Download model
python download_models.py
```

Then update `backend/ml/wav2lip_processor.py` to use the model.

### 5. Configure Environment Variables

Edit `backend/.env`:

```env
# Avatar Configuration
AVATAR_FACE_PATH=assets/avatar_face.png
AVATAR_OUTPUT_DIR=outputs/videos
```

## API Endpoints

### Generate Evaluation + Avatar Video
```bash
POST /generate-avatar-video
Content-Type: application/json

{
    "role": "Backend Engineer",
    "question": "Explain your most complex project",
    "answer": "I built a distributed system that..."
}

# Response includes evaluation + video path
```

### Generate Video from Text Only
```bash
POST /video/generate
Content-Type: application/json

{
    "text": "Great job on your response! Keep practicing on concurrency.",
    "video_id": "custom_feedback_01"  # Optional
}
```

### Download Generated Video
```bash
GET /video/{video_id}

# Returns MP4 file
```

### Cleanup Intermediate Files
```bash
POST /video/{video_id}/cleanup

# Removes temporary audio and animation files, keeps final MP4
```

## Current Implementation Status

- ✅ TTS Generator: Functional with pyttsx3
- ✅ Pipeline orchestration: Complete
- ✅ API endpoints: Ready
- ⏳ SadTalker integration: Placeholder (needs full model setup)
- ⏳ Wav2Lip integration: Placeholder (needs full model setup)

## Current Limitations (CPU-only mode)

1. **Processing Speed**: Expect 2-5 minutes per video on CPU
2. **Quality**: Best with GPU (add CUDA when available)
3. **Placeholder Output**: Currently generates test videos until models are properly set up

## Migration from VIDNOZ

Legacy endpoints still work:
- `POST /avatar-script` - Returns text script (no video)

New endpoints:
- `POST /generate-avatar-video` - Complete pipeline
- `POST /video/generate` - Video only
- `GET /video/{video_id}` - Download
- `POST /video/{video_id}/cleanup` - Cleanup

## Performance Tips

1. **Pre-optimize images**: Compress avatar face image to <2MB
2. **Shorter text**: Keep feedback text under 200 words
3. **Batch processing**: For multiple videos, use async queue
4. **GPU acceleration**: Upgrade to GPU-enabled backend for 10x speedup

## Troubleshooting

### "Avatar face image not found"
- Ensure `assets/avatar_face.png` exists
- Check `AVATAR_FACE_PATH` in `.env`
- Image must be readable PNG/JPG

### "TTS engine not initialized"  
- On Windows: Usually auto-installed
- On Linux: May need `espeak` system package: `sudo apt-get install espeak`
- On Mac: May need `brew install espeak`

### Video file too large
- Reduce resolution in `sadtalker_generator.py`
- Enable compression in ffmpeg settings
- Use short audio for testing

## Next Steps

1. ✅ Place avatar face image in `backend/assets/`
2. ✅ Test with `POST /video/generate` endpoint
3. ⏳ Install full SadTalker repository for production quality
4. ⏳ Install full Wav2Lip repository for better lip-sync
5. ⏳ Add GPU support for faster processing

## References

- [SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
- [Wav2Lip GitHub](https://github.com/Rudrabha/Wav2Lip)
- [pyttsx3 Docs](https://pyttsx3.readthedocs.io)
