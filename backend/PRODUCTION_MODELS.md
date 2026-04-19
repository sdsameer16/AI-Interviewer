# Production Model Integration Guide

## Overview

The current implementation uses **placeholders** for SadTalker and Wav2Lip. This guide shows how to integrate the full models for production-quality video generation.

## SadTalker Integration

### Installation

```bash
# 1. Clone SadTalker
git clone https://github.com/OpenTalker/SadTalker.git
cd SadTalker

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download model weights
python download_models.py

# This downloads:
# - face_restoration_model.pth (~350MB)
# - detection_Resnet50_Final.pth (~100MB)
# - parsing_parsenet.pth (~80MB)
# - face_segmentation.pth (~360MB)
# - expression_estimator.pth (~140MB)
# - gaze_estimator.pth (~90MB)
# - shape_predictor_68_face_landmarks.dat (~100MB)
# - audeogan.pth (speech-driven) (~50MB)
# - mapping_00109-model.pth.tar (~200MB)

# Total size: ~1.5GB
```

### Integration

Update `backend/ml/sadtalker_generator.py`:

```python
from sadtalker import SadTalker

class SadTalkerGenerator:
    def __init__(self, preprocess: str = "full", resolution: tuple = (1080, 1080)):
        self.device = "cpu"  # or "cuda" for GPU
        
        # Initialize SadTalker
        checkpoint_path = "path/to/SadTalker/checkpoints"
        self.sadtalker = SadTalker(
            checkpoint_path=checkpoint_path,
            dim_38="/path/to/SadTalker/checkpoints/mapping_00109-model.pth.tar",
            device=self.device,
            preprocess=preprocess
        )
    
    def generate(self, face_image_path: str, audio_path: str, output_path: str):
        # Use full SadTalker model
        result = self.sadtalker.predict(
            face_image_path,
            audio_path,
            save_video_path=output_path,
            use_enhancer=True
        )
        return output_path
```

### Performance Notes

- **CPU**: 2-5 minutes per video
- **NVIDIA GPU**: 30-60 seconds per video  
- **Resolution**: 1080p recommended (can go higher with padding)
- **Frame Rate**: 25 fps default

## Wav2Lip Integration

### Installation

```bash
# 1. Clone Wav2Lip
git clone https://github.com/Rudrabha/Wav2Lip.git
cd Wav2Lip

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download model weights
python download_models.py

# This downloads:
# - face_det_v1.0_det.pb (~127MB) - Face detection
# - wav2lip.pth (~420MB) - Main model
# - face_parse_PyTorch.ckpt (~345MB) - Face parsing
# - appearance_encoder.pkl (~97MB) - Encoder
# - mel_model.pkl (~111MB) - Audio model

# Total size: ~1.1GB
```

### Integration  

Update `backend/ml/wav2lip_processor.py`:

```python
import cv2
import numpy as np
from wav2lip_inference import Wav2Lip

class Wav2LipProcessor:
    def __init__(self, device: str = "cpu"):
        self.device = device
        checkpoint_path = "path/to/Wav2Lip/checkpoints/wav2lip.pth"
        
        self.model = Wav2Lip(
            checkpoint_path=checkpoint_path,
            device=self.device
        )
    
    def process(self, video_path: str, audio_path: str, output_path: str):
        # Process video with Wav2Lip
        self.model.generate(
            face=video_path,
            audio=audio_path,
            outfile=output_path,
            fps=25,
            pads=[0, 10, 0, 0]  # top, bottom, left, right padding
        )
        return output_path
```

### Performance Notes

- **CPU**: 1-3 minutes per video
- **NVIDIA GPU**: 15-30 seconds per video
- **Quality**: Best with 720p+ source video

## Combined Pipeline Performance

### Expected Total Time (per 30-second video)

| Config | SadTalker | Wav2Lip | Total |
|--------|-----------|---------|-------|
| CPU | 2-5 min | 1-3 min | **3-8 min** |
| NVIDIA GPU | 30-60s | 15-30s | **45-90s** |

### Recommended Setup

For production interviews:
```yaml
- Hardware: NVIDIA A100 or RTX 4090 GPU
- Memory: 16GB+ VRAM
- Storage: 2.5GB minimum (models + temp files)
- Python: 3.10+
- CUDA: 11.8+ (for GPU acceleration)
```

## GPU Acceleration Setup

### Install CUDA Support

```bash
# Install PyTorch with CUDA
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify CUDA
python -c "import torch; print(torch.cuda.is_available())"
```

### Update Configuration

In `backend/ml/sadtalker_generator.py`:
```python
self.device = "cuda" if torch.cuda.is_available() else "cpu"
```

In `backend/ml/wav2lip_processor.py`:
```python
self.device = "cuda" if torch.cuda.is_available() else "cpu"
```

## Docker Deployment

For containerized deployment with GPU:

```dockerfile
FROM nvidia/cuda:11.8.0-runtime-ubuntu22.04

WORKDIR /app

# Install dependencies
COPY backend/requirements.txt .
RUN pip install -r requirements.txt

# Install SadTalker
RUN git clone https://github.com/OpenTalker/SadTalker.git
WORKDIR /app/SadTalker
RUN pip install -r requirements.txt && python download_models.py

# Install Wav2Lip
RUN git clone https://github.com/Rudrabha/Wav2Lip.git /app/Wav2Lip
WORKDIR /app/Wav2Lip  
RUN pip install -r requirements.txt && python download_models.py

# Copy backend
COPY backend /app/backend
WORKDIR /app

EXPOSE 8000
CMD ["python", "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0"]
```

## Testing Integration

Once full models are installed:

```python
# Test script
from backend.ml.avatar_pipeline import AvatarPipeline
import time

pipeline = AvatarPipeline("backend/assets/avatar_face.png")

text = "Your technical knowledge is excellent! Keep improving communication skills."

start = time.time()
result = pipeline.generate(text)
end = time.time()

print(f"Video generated in {end - start:.1f} seconds")
print(f"Path: {result['video_path']}")
```

## Current Limitations & Roadmap

### Current (Placeholder Mode)
- ✅ API fully functional
- ✅ TTS working
- ✅ Pipeline orchestration complete
- ⏳ SadTalker: Placeholder output
- ⏳ Wav2Lip: Placeholder output

### With Full Models (Production)
- ✅ Photo-realistic facial animation
- ✅ High-quality lip-sync
- ✅ Multi-language support
- ✅ Custom expressions & emotions
- ⏳ Real-time generation (requires GPU)
- ⏳ Streaming output

## Troubleshooting

### Model Download Fails
```bash
# Manual download
wget https://download.openai.com/whisper/models/MODEL.pth
# Place in checkpoints directory
```

### Out of Memory
```bash
# Reduce resolution
resolution = (720, 720)  # Instead of (1080, 1080)

# Or use smaller models
use_fp16 = True  # 16-bit precision
```

### CUDA Not Found
```bash
# Reinstall PyTorch with correct CUDA version
pip install torch --index-url https://download.pytorch.org/whl/cu118 --force-reinstall
```

## References

- [SadTalker Paper](https://arxiv.org/abs/2211.12194)
- [Wav2Lip Paper](https://arxiv.org/abs/2008.10010)
- [CUDA Toolkit](https://developer.nvidia.com/cuda-toolkit)
- [PyTorch Performance Tips](https://pytorch.org/tutorials/recipes/recipes/tuning_guide.html)

## Support

For detailed documentation:
- SadTalker: https://github.com/OpenTalker/SadTalker#readme
- Wav2Lip: https://github.com/Rudrabha/Wav2Lip#readme
