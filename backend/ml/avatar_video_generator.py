"""
Avatar Video Generation with Speaking Animation
Uses JPEG image + audio to create speaking avatar videos with mouth movement
"""

import os
import logging
import cv2
import numpy as np
from pathlib import Path
import tempfile
import librosa
from typing import Tuple
from PIL import Image, ImageDraw

logger = logging.getLogger(__name__)


class AvatarVideoGenerator:
    """Generate avatar videos with animated mouth synchronized to audio"""
    
    def __init__(self, resolution: Tuple[int, int] = (720, 720)):
        """
        Initialize avatar video generator
        
        Args:
            resolution: Output video resolution (width, height)
        """
        self.resolution = resolution
        self.fps = 30
        self.mouth_positions = self._generate_mouth_positions()
        logger.info("Avatar video generator initialized")
    
    def _generate_mouth_positions(self):
        """Generate mouth movement shapes for speaking animation"""
        positions = {
            'closed': [(0.35, 0.65), (0.65, 0.65), (0.65, 0.70), (0.35, 0.70)],
            'open_small': [(0.35, 0.62), (0.65, 0.62), (0.68, 0.70), (0.32, 0.70)],
            'open_medium': [(0.32, 0.60), (0.68, 0.60), (0.70, 0.72), (0.30, 0.72)],
            'open_wide': [(0.30, 0.58), (0.70, 0.58), (0.72, 0.75), (0.28, 0.75)],
        }
        return positions
    
    def generate(self, face_image_path: str, audio_path: str, output_path: str = None) -> dict:
        """
        Generate avatar video with lip-sync
        
        Args:
            face_image_path: Path to face image (JPG or PNG)
            audio_path: Path to audio file (WAV)
            output_path: Where to save video
            
        Returns:
            Dictionary with video_path and metadata
        """
        if not os.path.exists(face_image_path):
            raise FileNotFoundError(f"Face image not found: {face_image_path}")
        
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        if output_path is None:
            output_path = os.path.join(tempfile.gettempdir(), "avatar_video.mp4")
        
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        
        try:
            logger.info(f"Generating avatar video: {face_image_path}")
            
            # Load face image
            face_img = cv2.imread(face_image_path)
            if face_img is None:
                raise ValueError(f"Could not load image: {face_image_path}")
            
            # Resize face to target resolution
            face_img = cv2.resize(face_img, self.resolution)
            
            # Load and analyze audio for lip-sync
            logger.info("Analyzing audio for lip-sync...")
            y, sr = librosa.load(audio_path, sr=None)
            duration = librosa.get_duration(y=y, sr=sr)
            
            # Extract energy/intensity from audio for mouth movements
            S = librosa.feature.melspectrogram(y=y, sr=sr)
            energy = np.sqrt(np.mean(S**2, axis=0))  # Energy per frame
            energy_normalized = (energy - energy.min()) / (energy.max() - energy.min() + 1e-8)
            
            # Resample energy to match video frames
            total_frames = int(duration * self.fps)
            energy_frames = np.interp(
                np.linspace(0, len(energy_normalized) - 1, total_frames),
                np.arange(len(energy_normalized)),
                energy_normalized
            )
            
            logger.info(f"Creating {total_frames} frames at {self.fps} FPS")
            
            # Create video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, self.fps, self.resolution)
            
            # Generate frames with synchronized mouth movements
            for frame_idx in range(total_frames):
                # Create frame copy
                frame = face_img.copy()
                
                # Determine mouth opening based on audio energy
                energy = energy_frames[frame_idx]
                
                # Map energy to mouth positions
                if energy < 0.2:
                    mouth_shape = 'closed'
                elif energy < 0.4:
                    mouth_shape = 'open_small'
                elif energy < 0.7:
                    mouth_shape = 'open_medium'
                else:
                    mouth_shape = 'open_wide'
                
                # Draw mouth on frame
                frame = self._draw_mouth(frame, mouth_shape, energy)
                
                # Add subtle head movement for realism
                if frame_idx % 10 == 0 and frame_idx > 0:
                    frame = self._add_subtle_movement(frame, energy)
                
                # Write frame
                out.write(frame)
            
            out.release()
            
            if not os.path.exists(output_path):
                raise RuntimeError(f"Failed to create video at {output_path}")
            
            logger.info(f"Avatar video created: {output_path}")
            
            return {
                "success": True,
                "video_path": output_path,
                "duration": duration,
                "resolution": self.resolution,
                "fps": self.fps,
                "total_frames": total_frames
            }
            
        except Exception as e:
            logger.error(f"Video generation failed: {e}")
            raise
    
    def _draw_mouth(self, frame: np.ndarray, mouth_shape: str, energy: float) -> np.ndarray:
        """Draw animated mouth on frame"""
        try:
            # Get mouth position (roughly centered, lower face)
            h, w = frame.shape[:2]
            mouth_coords = self.mouth_positions.get(mouth_shape, self.mouth_positions['closed'])
            
            # Convert relative coordinates to pixel coordinates
            mouth_pixels = [
                (int(x * w), int(y * h)) for x, y in mouth_coords
            ]
            
            # Draw mouth as filled polygon
            mouth_color = (50, 50, 50)  # Dark gray for mouth
            cv2.fillPoly(frame, [np.array(mouth_pixels, dtype=np.int32)], mouth_color)
            
            # Add mouth outline
            cv2.polylines(frame, [np.array(mouth_pixels, dtype=np.int32)], True, (100, 100, 100), 2)
            
            return frame
        except Exception as e:
            logger.warning(f"Could not draw mouth: {e}")
            return frame
    
    def _add_subtle_movement(self, frame: np.ndarray, energy: float) -> np.ndarray:
        """Add subtle head movements for realism"""
        try:
            h, w = frame.shape[:2]
            
            # Small rotation based on energy
            angle = int(energy * 3)  # Small angle
            center = (w // 2, h // 2)
            rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
            frame = cv2.warpAffine(frame, rotation_matrix, (w, h), borderMode=cv2.BORDER_REPLICATE)
            
            return frame
        except Exception as e:
            logger.warning(f"Could not add movement: {e}")
            return frame


def test_avatar_generation():
    """Test the avatar video generator"""
    gen = AvatarVideoGenerator()
    print("✅ Avatar video generator initialized successfully")


if __name__ == "__main__":
    test_avatar_generation()
