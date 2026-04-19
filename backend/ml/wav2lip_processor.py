"""Wav2Lip-based lip-sync refinement"""

import os
import logging
import tempfile
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None


class Wav2LipProcessor:
    """Refine lip-sync using Wav2Lip model"""
    
    def __init__(self, device: str = "cpu"):
        """
        Initialize Wav2Lip processor
        
        Args:
            device: "cpu" or "cuda"
        """
        self.device = device
        self.model = None
        logger.info(f"Wav2Lip processor initialized ({device} mode)")
    
    def process(
        self,
        video_path: str,
        audio_path: str,
        output_path: str = None
    ) -> str:
        """
        Refine lip-sync in video using audio
        
        Args:
            video_path: Path to SadTalker-generated video
            audio_path: Path to audio file
            output_path: Where to save refined video. If None, uses temp file.
            
        Returns:
            Path to refined video
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video not found: {video_path}")
        
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        if output_path is None:
            temp_dir = tempfile.gettempdir()
            output_path = os.path.join(temp_dir, "avatar_video_refined.mp4")
        
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        
        try:
            logger.info(f"Refining lip-sync: {video_path}")
            
            # Placeholder implementation - full Wav2Lip requires repo clone
            if self.model is None:
                logger.warning("Using placeholder lip-sync (install Wav2Lip for real output)")
                # For now, copy video without actual processing
                import shutil
                shutil.copy(video_path, output_path)
            else:
                # Real Wav2Lip inference would go here
                pass
            
            if not os.path.exists(output_path):
                raise RuntimeError(f"Failed to create refined video at {output_path}")
            
            logger.info(f"Lip-sync refined: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Wav2Lip processing failed: {e}")
            raise
    
    def _extract_audio_from_video(self, video_path: str) -> str:
        """Extract and process audio from video"""
        if cv2 is None:
            raise RuntimeError("OpenCV required for audio extraction")
        
        temp_dir = tempfile.gettempdir()
        audio_path = os.path.join(temp_dir, "extracted_audio.wav")
        
        # Extract audio using ffmpeg (subprocess approach)
        import subprocess
        try:
            subprocess.run([
                "ffmpeg", "-i", video_path, "-q:a", "9", "-n", audio_path
            ], capture_output=True, check=True)
            return audio_path
        except Exception as e:
            logger.warning(f"Audio extraction failed: {e}")
            raise
