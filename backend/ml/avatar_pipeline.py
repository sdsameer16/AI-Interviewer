"""Complete pipeline: TTS -> Avatar Video with Lip-Sync"""

import os
import logging
import tempfile
import subprocess
from typing import Optional
from pathlib import Path

from .tts_generator import TTSGenerator
from .avatar_video_generator import AvatarVideoGenerator

logger = logging.getLogger(__name__)


class AvatarPipeline:
    """End-to-end avatar video generation pipeline"""
    
    def __init__(self, avatar_face_path: str, output_dir: str = None):
        """
        Initialize pipeline
        
        Args:
            avatar_face_path: Path to avatar face image (JPG or PNG)
            output_dir: Directory for output videos. If None, uses temp directory.
        """
        if not os.path.exists(avatar_face_path):
            raise FileNotFoundError(f"Avatar face image not found: {avatar_face_path}")
        
        self.avatar_face_path = avatar_face_path
        self.output_dir = output_dir or tempfile.gettempdir()
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Initialize components
        self.tts = TTSGenerator()
        self.video_gen = AvatarVideoGenerator(resolution=(720, 720))
        
        logger.info(f"Avatar pipeline initialized with face: {avatar_face_path}")
    
    def generate(self, text: str, video_id: str = None) -> dict:
        """
        Generate complete avatar video from text
        
        Args:
            text: Question text to generate video from
            video_id: Unique identifier for this generation. If None, uses timestamp.
            
        Returns:
            Dictionary with video_path and metadata
        """
        if not text or len(text.strip()) < 10:
            raise ValueError("Text must be at least 10 characters")
        
        if video_id is None:
            import time
            video_id = f"avatar_{int(time.time())}"
        
        try:
            logger.info(f"Starting avatar video generation: {video_id}")
            
            # Stage 1: Generate speech from text
            logger.info("Stage 1/2: Generating speech audio...")
            audio_path = self._generate_audio(text, video_id)
            
            # Stage 2: Create video with lip-sync
            logger.info("Stage 2/2: Creating video with lip-sync...")
            final_video = self._generate_video(audio_path, video_id)
            
            logger.info(f"Avatar video generation complete: {final_video}")
            
            return {
                "success": True,
                "video_path": final_video,
                "video_id": video_id,
                "text": text,
                "audio_path": audio_path
            }
            
        except Exception as e:
            logger.error(f"Avatar generation failed: {e}")
            raise
    
    def _generate_audio(self, text: str, video_id: str) -> str:
        """Generate audio from text using TTS"""
        audio_path = os.path.join(self.output_dir, f"{video_id}_audio.wav")
        logger.info(f"Generating audio: {audio_path}")
        return self.tts.generate(text, audio_path)
    
    def _generate_video(self, audio_path: str, video_id: str) -> str:
        """Generate video with lip-sync using avatar image"""
        output_path = os.path.join(self.output_dir, f"{video_id}_final.mp4")
        raw_output_path = os.path.join(self.output_dir, f"{video_id}_raw.mp4")
        logger.info(f"Generating video with lip-sync: {raw_output_path}")

        result = self.video_gen.generate(self.avatar_face_path, audio_path, raw_output_path)
        generated_path = result.get("video_path", raw_output_path)

        # Convert to browser-compatible H.264 so HTML5 video can always decode it.
        ffmpeg_cmd = [
            "ffmpeg",
            "-y",
            "-i",
            generated_path,
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            "-an",
            output_path,
        ]

        try:
            subprocess.run(ffmpeg_cmd, check=True, capture_output=True, text=True)
            if os.path.exists(generated_path) and generated_path != output_path:
                os.remove(generated_path)
            return output_path
        except Exception as e:
            logger.warning(f"FFmpeg transcode failed, using raw video: {e}")
            return generated_path
    
    def cleanup(self, video_id: str, keep_final: bool = True):
        """
        Clean up intermediate files
        
        Args:
            video_id: Video ID to clean up
            keep_final: If True, only keep final video
        """
        if keep_final:
            final_video = os.path.join(self.output_dir, f"{video_id}_final.mp4")
            # Remove intermediate files
            for suffix in ["_audio.wav", "_animated.mp4"]:
                path = os.path.join(self.output_dir, f"{video_id}{suffix}")
                if os.path.exists(path):
                    os.remove(path)
                    logger.info(f"Cleaned up: {path}")
