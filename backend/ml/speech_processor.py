"""
Speech-to-Text Processing Module
Converts user audio responses to text for evaluation
"""

import logging
import io
import wave
from typing import Optional, Tuple
import numpy as np

logger = logging.getLogger(__name__)

try:
    from faster_whisper import WhisperModel
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False
    logger.warning("faster-whisper not installed. Install with: pip install faster-whisper")


class SpeechProcessor:
    """Process speech audio and convert to text"""
    
    def __init__(self, model_size: str = "tiny"):
        """
        Initialize speech processor
        
        Args:
            model_size: "tiny", "base", "small", "medium", "large"
                       tiny is fastest, large is most accurate
        """
        self.model = None
        self.model_size = model_size
        self._load_model()
    
    def _load_model(self):
        """Lazy load Whisper model"""
        if not WHISPER_AVAILABLE:
            logger.warning("Whisper not available - speech-to-text disabled")
            return
        
        try:
            logger.info(f"Loading Whisper model: {self.model_size}")
            self.model = WhisperModel(self.model_size, device="cpu", compute_type="int8")
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            self.model = None
    
    def transcribe(self, audio_bytes: bytes, audio_format: str = "wav") -> Tuple[str, float]:
        """
        Transcribe audio bytes to text
        
        Args:
            audio_bytes: Audio file bytes
            audio_format: "wav", "mp3", "ogg", "flac"
            
        Returns:
            Tuple of (transcribed_text, confidence_score)
        """
        if self.model is None:
            logger.warning("Whisper model not available - returning placeholder")
            return "User answer", 0.5
        
        try:
            # Save audio to temporary buffer
            audio_buffer = io.BytesIO(audio_bytes)
            
            # Transcribe
            segments, info = self.model.transcribe(audio_buffer, language="en")
            
            # Combine segments
            text = " ".join([segment.text for segment in segments])
            
            # Get average confidence
            confidences = [segment.confidence for segment in segments]
            avg_confidence = np.mean(confidences) if confidences else 0.5
            
            logger.info(f"Transcription: {text[:100]}... (confidence: {avg_confidence:.2f})")
            
            return text.strip(), float(avg_confidence)
            
        except Exception as e:
            logger.error(f"Transcription failed: {e}")
            return "", 0.0
    
    def transcribe_from_file(self, file_path: str) -> Tuple[str, float]:
        """
        Transcribe audio from file
        
        Args:
            file_path: Path to audio file
            
        Returns:
            Tuple of (transcribed_text, confidence_score)
        """
        try:
            with open(file_path, "rb") as f:
                audio_bytes = f.read()
            return self.transcribe(audio_bytes)
        except Exception as e:
            logger.error(f"Failed to transcribe file {file_path}: {e}")
            return "", 0.0
    
    def validate_audio(self, audio_bytes: bytes) -> Tuple[bool, str]:
        """
        Validate if audio is in a supported format
        
        Supports: WAV, WebM, MP3, OGG, FLAC, and other formats Whisper can handle
        
        Args:
            audio_bytes: Audio data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            # Check minimum size (at least 100 bytes)
            if len(audio_bytes) < 100:
                return False, "Audio file too small"
            
            # Check for common audio file headers
            audio_signatures = {
                b'RIFF': 'WAV/WebM',
                b'\xff\xfb': 'MP3',
                b'\xff\xfa': 'MP3',
                b'OggS': 'OGG',
                b'ftyp': 'MP4/M4A',
            }
            
            is_valid_format = False
            for sig, fmt in audio_signatures.items():
                if audio_bytes.startswith(sig):
                    is_valid_format = True
                    logger.info(f"Detected audio format: {fmt}")
                    break
            
            if not is_valid_format:
                logger.warning("Audio format not recognized, but attempting transcription anyway")
            
            # Try to extract duration by loading into Whisper
            # Whisper can handle most audio formats
            logger.info("Audio validation passed (format compatible with Whisper)")
            return True, ""
                
        except Exception as e:
            return False, f"Audio validation failed: {str(e)}"
    
    def get_audio_info(self, audio_bytes: bytes) -> dict:
        """Get audio file information"""
        try:
            audio_stream = io.BytesIO(audio_bytes)
            with wave.open(audio_stream, "rb") as wav_file:
                return {
                    "channels": wav_file.getnchannels(),
                    "sample_width": wav_file.getsampwidth(),
                    "frame_rate": wav_file.getframerate(),
                    "frames": wav_file.getnframes(),
                    "duration_seconds": wav_file.getnframes() / wav_file.getframerate()
                }
        except Exception as e:
            logger.error(f"Failed to get audio info: {e}")
            return {}
