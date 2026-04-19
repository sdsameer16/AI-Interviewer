"""Configuration settings for the application"""
import os
from typing import Optional
from dotenv import load_dotenv


load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


class Settings:
    """Application settings loaded from environment variables"""
    
    # API Settings
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_PORT: int = int(os.getenv("API_PORT", "8000"))
    
    # ML Settings
    SEMANTIC_MODEL: str = os.getenv("SEMANTIC_MODEL", "all-MiniLM-L6-v2")
    AI_DETECTOR_THRESHOLD: float = float(os.getenv("AI_DETECTOR_THRESHOLD", "0.6"))
    
    # Vidnoz Settings
    VIDNOZ_API_KEY: Optional[str] = os.getenv("VIDNOZ_API_KEY")
    VIDNOZ_AVATAR_ID: Optional[str] = os.getenv("VIDNOZ_AVATAR_ID")

    # D-ID Settings
    DID_API_KEY: Optional[str] = os.getenv("DID_API_KEY")
    AVATAR_IMAGE_URL: Optional[str] = os.getenv("AVATAR_IMAGE_URL")
    
    # Database Settings
    DATABASE_URL: Optional[str] = os.getenv("DATABASE_URL")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
