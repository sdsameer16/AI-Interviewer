"""Text-to-Speech generator for avatar responses"""

import os
import logging
from pathlib import Path
import tempfile

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

logger = logging.getLogger(__name__)


class TTSGenerator:
    """Generate speech audio from text"""
    
    def __init__(self):
        """Initialize TTS engine"""
        self.engine = None
        if pyttsx3:
            try:
                self.engine = pyttsx3.init()
                # Use faster speech rate for CPU optimization
                self.engine.setProperty('rate', 150)  # words per minute
                self.engine.setProperty('volume', 0.9)
            except Exception as e:
                logger.warning(f"Failed to initialize pyttsx3: {e}. Will use fallback.")
    
    def generate(self, text: str, output_path: str = None) -> str:
        """
        Generate speech audio from text
        
        Args:
            text: Text to convert to speech
            output_path: Where to save audio file. If None, uses temp file.
            
        Returns:
            Path to generated audio file
        """
        if not text or len(text.strip()) == 0:
            raise ValueError("Text cannot be empty")
        
        if output_path is None:
            temp_dir = tempfile.gettempdir()
            output_path = os.path.join(temp_dir, "avatar_speech.wav")
        
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        
        if self.engine is None:
            logger.error("TTS engine not available")
            raise RuntimeError("Text-to-speech engine not initialized")
        
        try:
            logger.info(f"Generating speech for: {text[:50]}...")
            self.engine.save_to_file(text, output_path)
            self.engine.runAndWait()
            
            if not os.path.exists(output_path):
                raise RuntimeError(f"Failed to create audio file at {output_path}")
            
            logger.info(f"Speech generated: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"TTS generation failed: {e}")
            raise
