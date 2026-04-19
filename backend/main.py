from fastapi import FastAPI, HTTPException, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
import numpy as np
import os
import logging
import asyncio
import json
import aiohttp

from .ml.evaluator import InterviewEvaluator
from .ml.ai_detector import AIDetector
from .ml.avatar_pipeline import AvatarPipeline
from .ml.advanced_interview import AdvancedInterviewManager
from .ml.speech_processor import SpeechProcessor
from .ml.realtime_avatar import RealtimeAvatarStreamer
from .ml.tts_generator import TTSGenerator
from .config import settings

# Initialize
app = FastAPI(
    title="AI Interview Evaluator",
    description="Evaluate technical interview answers using ML with avatar video generation",
    version="2.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Serve static assets (avatar images, etc.)
# Mount both backend/assets and root assets directory
assets_dir_backend = os.path.abspath(os.path.join(os.path.dirname(__file__), "assets"))
assets_dir_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets"))

# Prefer backend assets, fallback to root assets
assets_dir = assets_dir_backend if os.path.exists(assets_dir_backend) else assets_dir_root

if os.path.exists(assets_dir):
    app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")
    logger.info(f"Static files mounted from: {assets_dir}")
else:
    logger.warning(f"Assets directory not found at {assets_dir_backend} or {assets_dir_root}")

# Initialize ML models
try:
    evaluator = InterviewEvaluator()
    ai_detector = AIDetector()
    speech_processor = SpeechProcessor("tiny")  # tiny model for fast transcription
    advanced_interview = None  # Lazy load on first use
except Exception as e:
    logger.error(f"Failed to initialize ML models: {e}")
    advanced_interview = None
    speech_processor = None

# Initialize Avatar Pipeline
avatar_pipeline = None
avatar_output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "outputs", "videos"))

# Try to find avatar image from multiple paths
avatar_face_path = None
avatar_search_paths = [
    os.path.join(os.path.dirname(__file__), "assets", "avatar_face.jpeg"),  # backend/assets/
    os.path.join(os.path.dirname(__file__), "..", "assets", "avatar_face.jpeg"),  # assets/ at root
    os.path.abspath("assets/avatar_face.jpeg"),
    os.path.abspath("backend/assets/avatar_face.jpeg"),
]

for search_path in avatar_search_paths:
    if os.path.exists(search_path):
        avatar_face_path = os.path.abspath(search_path)
        logger.info(f"Found avatar image at: {avatar_face_path}")
        break

try:
    if avatar_face_path:
        os.makedirs(avatar_output_dir, exist_ok=True)
        avatar_pipeline = AvatarPipeline(avatar_face_path, avatar_output_dir)
        logger.info(f"Avatar pipeline initialized successfully with face: {avatar_face_path}")
    else:
        logger.warning("Avatar face image not found. Video generation disabled.")
except Exception as e:
    logger.error(f"Failed to initialize avatar pipeline: {e}")
    avatar_pipeline = None

# Initialize D-ID Streamer
if settings.DID_API_KEY:
    avatar_streamer = RealtimeAvatarStreamer(api_key=settings.DID_API_KEY)
else:
    avatar_streamer = None
    logger.warning("D-ID API key not found. Real-time avatar will be disabled.")

# Request/Response Models
class EvaluationRequest(BaseModel):
    role: str
    question: str
    answer: str


class EvaluationResponse(BaseModel):
    score: float
    strengths: str
    weakness: str
    ai_probability: float
    ai_reason: str
    style_classification: str
    avatar_prompt: str


class VideoGenerationRequest(BaseModel):
    """Request to generate avatar video"""
    text: str
    video_id: Optional[str] = None


class VideoGenerationResponse(BaseModel):
    """Response from video generation"""
    success: bool
    video_id: str
    video_path: str
    message: str


class AvatarVideoResponse(BaseModel):
    """Complete response with evaluation + video"""
    evaluation: EvaluationResponse
    video: Optional[VideoGenerationResponse] = None


class StartInterviewRequest(BaseModel):
    """Request to start an interview session"""
    role: str
    difficulty: str = "medium"  # easy, medium, hard


class StartInterviewResponse(BaseModel):
    """Response when starting an interview"""
    session_started: bool
    role: str
    difficulty: str
    first_question: str


class AdvancedEvaluationRequest(BaseModel):
    """Advanced evaluation with plagiarism and AI detection"""
    answer: str
    question: str
    role: str


class AdvancedEvaluationResponse(BaseModel):
    """Advanced evaluation response with multiple metrics"""
    success: bool
    score: float
    base_score: float
    strengths: str
    weakness: str
    
    # Advanced metrics
    communication_score: float
    technical_depth: float
    plagiarism_score: float
    clarity_score: float
    relevance_score: float
    completeness_score: float
    
    # AI detection
    ai_probability: float
    ai_confidence: str
    ai_reason: str
    
    # Feedback
    feedback: str
    recommendations: list
    avatar_prompt: str


class HealthResponse(BaseModel):
    status: str
    models_loaded: bool


# Routes
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        models_loaded=True
    )


@app.post("/evaluate", response_model=EvaluationResponse)
async def evaluate_answer(request: EvaluationRequest):
    """
    Evaluate a candidate's interview answer
    
    Args:
        request: Contains role, question, and answer
    
    Returns:
        Evaluation with score, strengths, weaknesses, and AI detection
    """
    try:
        # Validate input
        if not request.answer or len(request.answer.strip()) < 20:
            raise HTTPException(
                status_code=400,
                detail="Answer must be at least 20 characters"
            )
        
        # Run evaluation
        score = evaluator.score_answer(
            role=request.role,
            question=request.question,
            answer=request.answer
        )
        
        # Detect AI
        ai_prob, ai_reason, style = ai_detector.detect(request.answer)
        
        # Generate avatar prompt
        avatar_prompt = generate_avatar_prompt(
            score=score,
            strengths=score.get("strengths"),
            weakness=score.get("weakness"),
            ai_detected=ai_prob > 0.6
        )
        
        return EvaluationResponse(
            score=score["score"],
            strengths=score["strengths"],
            weakness=score["weakness"],
            ai_probability=ai_prob,
            ai_reason=ai_reason,
            style_classification=style,
            avatar_prompt=avatar_prompt
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Evaluation error: {e}")
        raise HTTPException(status_code=500, detail="Evaluation failed")


@app.post("/avatar-script")
async def generate_avatar_script(request: EvaluationRequest):
    """Generate avatar script from evaluation (legacy endpoint)"""
    try:
        eval_result = await evaluate_answer(request)
        return {"script": eval_result.avatar_prompt}
    except Exception as e:
        logger.error(f"Avatar script error: {e}")
        raise HTTPException(status_code=500, detail="Script generation failed")


@app.post("/generate-avatar-video", response_model=AvatarVideoResponse)
async def generate_avatar_video(request: EvaluationRequest):
    """
    Complete pipeline: Evaluate answer + Generate avatar video with speech
    
    Returns evaluation + avatar video in one call
    """
    if avatar_pipeline is None:
        raise HTTPException(status_code=503, detail="Avatar video generation not available")
    
    try:
        # Evaluate the answer
        eval_result = await evaluate_answer(request)
        
        # Generate video from avatar prompt
        video_result = avatar_pipeline.generate(eval_result.avatar_prompt)
        
        video_response = VideoGenerationResponse(
            success=True,
            video_id=video_result["video_id"],
            video_path=video_result["video_path"],
            message="Avatar video generated successfully"
        )
        
        return AvatarVideoResponse(
            evaluation=eval_result,
            video=video_response
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Avatar video generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Video generation failed: {str(e)}")


@app.post("/video/generate", response_model=VideoGenerationResponse)
async def generate_video_only(request: VideoGenerationRequest):
    """
    Generate avatar video from text without evaluation
    
    Useful for generating videos from custom feedback text
    """
    if avatar_pipeline is None:
        raise HTTPException(status_code=503, detail="Avatar video generation not available")
    
    try:
        video_result = avatar_pipeline.generate(request.text, request.video_id)
        
        # Return URL instead of file path so frontend can fetch it
        video_url = f"/video/{video_result['video_id']}_final"
        
        return VideoGenerationResponse(
            success=True,
            video_id=video_result["video_id"],
            video_path=video_url,  # Return URL, not file path
            message="Video generated successfully"
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Video generation error: {e}")
        raise HTTPException(status_code=500, detail=f"Video generation failed: {str(e)}")


@app.get("/video/{video_id}")
async def download_video(video_id: str):
    """
    Download generated avatar video
    
    Args:
        video_id: ID of the video to download (with or without _final suffix)
        
    Returns:
        MP4 video file
    """
    if avatar_pipeline is None:
        raise HTTPException(status_code=503, detail="Avatar video generation not available")
    
    try:
        # Try exact path first
        video_path = os.path.join(avatar_pipeline.output_dir, f"{video_id}.mp4")
        
        # If not found and doesn't have _final suffix, try adding it
        if not os.path.exists(video_path) and not video_id.endswith("_final"):
            video_path = os.path.join(avatar_pipeline.output_dir, f"{video_id}_final.mp4")
        
        if not os.path.exists(video_path):
            logger.error(f"Video not found: {video_path}")
            raise HTTPException(status_code=404, detail=f"Video not found: {video_id}")
        
        logger.info(f"Serving video: {video_path}")
        
        return FileResponse(
            path=video_path,
            media_type="video/mp4",
            filename=f"avatar_video.mp4"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Video download error: {e}")
        raise HTTPException(status_code=500, detail="Failed to download video")


@app.post("/video/{video_id}/cleanup")
async def cleanup_video(video_id: str):
    """Clean up intermediate files for a video"""
    if avatar_pipeline is None:
        raise HTTPException(status_code=503, detail="Avatar video generation not available")
    
    try:
        avatar_pipeline.cleanup(video_id)
        return {"message": f"Cleaned up video {video_id}"}
    except Exception as e:
        logger.error(f"Cleanup error: {e}")
        raise HTTPException(status_code=500, detail="Cleanup failed")


# ======================== ADVANCED INTERVIEW SYSTEM ENDPOINTS ========================

@app.post("/interview/start", response_model=StartInterviewResponse)
async def start_interview(request: StartInterviewRequest):
    """
    Start a new interview session with dynamic questions
    
    Args:
        request: Contains role and difficulty level
        
    Returns:
        Session info + first question
    """
    interview_mgr = get_advanced_interview_manager()
    if interview_mgr is None:
        raise HTTPException(status_code=503, detail="Advanced interview system not available")
    
    try:
        result = interview_mgr.start_interview_session(
            role=request.role,
            difficulty=request.difficulty
        )
        
        return StartInterviewResponse(
            session_started=result["session_started"],
            role=result["role"],
            difficulty=result["difficulty"],
            first_question=result["first_question"]["question"]
        )
    except Exception as e:
        logger.error(f"Interview start error: {e}")
        raise HTTPException(status_code=500, detail="Failed to start interview")


@app.get("/interview/next-question")
async def get_next_question():
    """
    Get the next interview question
    
    Returns:
        Next question or completion status
    """
    interview_mgr = get_advanced_interview_manager()
    if interview_mgr is None:
        raise HTTPException(status_code=503, detail="Advanced interview system not available")
    
    try:
        result = interview_mgr.get_next_question()
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        return result
    except Exception as e:
        logger.error(f"Get question error: {e}")
        raise HTTPException(status_code=500, detail="Failed to get question")


@app.post("/interview/evaluate-advanced", response_model=AdvancedEvaluationResponse)
async def evaluate_answer_advanced(request: AdvancedEvaluationRequest):
    """
    Advanced evaluation with multiple metrics
    
    Includes:
    - Communication score
    - Technical depth
    - Plagiarism detection
    - AI detection
    - Professional feedback
    - Recommendations
    
    Args:
        request: Contains answer, question, and role
        
    Returns:
        Comprehensive evaluation report
    """
    interview_mgr = get_advanced_interview_manager()
    if interview_mgr is None:
        raise HTTPException(status_code=503, detail="Advanced interview system not available")
    
    try:
        result = interview_mgr.evaluate_answer_advanced(
            answer=request.answer,
            question=request.question,
            role=request.role
        )
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        return AdvancedEvaluationResponse(
            success=result["success"],
            score=result["score"],
            base_score=result["base_score"],
            strengths=result["strengths"],
            weakness=result["weakness"],
            communication_score=result["communication_score"],
            technical_depth=result["technical_depth"],
            plagiarism_score=result["plagiarism_score"],
            clarity_score=result["clarity_score"],
            relevance_score=result["relevance_score"],
            completeness_score=result["completeness_score"],
            ai_probability=result["ai_probability"],
            ai_confidence=result["ai_confidence"],
            ai_reason=result["ai_reason"],
            feedback=result["feedback"],
            recommendations=result["recommendations"],
            avatar_prompt=result["avatar_prompt"]
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Advanced evaluation error: {e}")
        raise HTTPException(status_code=500, detail=f"Advanced evaluation failed: {str(e)}")


# ======================== AUDIO INTERVIEW ENDPOINTS ========================

@app.post("/interview/evaluate-audio")
async def evaluate_audio_answer(
    audio: UploadFile = File(...),
    question: str = "",
    role: str = ""
):
    """
    Advanced flow: Evaluate audio answer for interview
    
    Steps:
    1. Receive audio file
    2. Transcribe to text using Whisper
    3. Evaluate text answer
    4. Return evaluation with metrics
    
    Args:
        audio: Audio file (WAV, MP3, etc.)
        question: The interview question
        role: Job role
        
    Returns:
        Comprehensive evaluation report with transcript
    """
    interview_mgr = get_advanced_interview_manager()
    if interview_mgr is None:
        raise HTTPException(status_code=503, detail="Advanced interview system not available")
    
    if speech_processor is None:
        raise HTTPException(status_code=503, detail="Speech-to-text not available. Install faster-whisper")
    
    try:
        # Read audio file
        audio_bytes = await audio.read()
        
        # Validate audio
        is_valid, error_msg = speech_processor.validate_audio(audio_bytes)
        if not is_valid:
            raise HTTPException(status_code=400, detail=f"Invalid audio: {error_msg}")
        
        # Transcribe audio to text
        logger.info("Transcribing audio...")
        transcribed_text, confidence = speech_processor.transcribe(audio_bytes)
        
        if not transcribed_text:
            raise HTTPException(status_code=400, detail="Could not transcribe audio. Please speak clearly.")
        
        logger.info(f"Transcription: {transcribed_text[:100]}... (confidence: {confidence:.2f})")
        
        # Evaluate the transcribed answer
        result = interview_mgr.evaluate_answer_advanced(
            answer=transcribed_text,
            question=question,
            role=role
        )
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        # Add transcription info to result
        result["transcript"] = transcribed_text
        result["transcription_confidence"] = confidence
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Audio evaluation error: {e}")
        raise HTTPException(status_code=500, detail=f"Audio evaluation failed: {str(e)}")


@app.post("/interview/speak-question")
async def speak_question(request: VideoGenerationRequest):
    """
    Generate audio of avatar speaking the interview question
    
    Args:
        text: Question text for avatar to speak
        video_id: Optional ID for caching
        
    Returns:
        Path/URL to audio file that can be played
    """
    if not request.text or len(request.text.strip()) < 5:
        raise HTTPException(status_code=400, detail="Question text too short")
    
    try:
        from .ml.tts_generator import TTSGenerator
        
        # Generate video ID if not provided
        if not request.video_id:
            import time
            request.video_id = f"q_{int(time.time() * 1000)}"
        
        # Generate audio using TTS
        tts = TTSGenerator()
        audio_output_dir = os.path.join(avatar_output_dir, "question_audio")
        os.makedirs(audio_output_dir, exist_ok=True)
        
        audio_path = os.path.join(audio_output_dir, f"{request.video_id}.wav")
        tts.generate(request.text, audio_path)
        
        logger.info(f"Generated question audio: {audio_path}")
        
        # Return a relative path that can be accessed via /download endpoint
        return {
            "success": True,
            "audio_path": audio_path,
            "video_id": request.video_id,
            "download_url": f"/download/audio/{request.video_id}",
            "message": "Question audio generated"
        }
        
    except Exception as e:
        logger.error(f"Question TTS error: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate question audio: {str(e)}")


@app.get("/download/audio/{audio_id}")
async def download_question_audio(audio_id: str):
    """
    Download question audio file to be played in browser
    
    Args:
        audio_id: ID of the audio file
        
    Returns:
        Audio file as MP3/WAV for browser playback
    """
    try:
        audio_path = os.path.join(avatar_output_dir, "question_audio", f"{audio_id}.wav")
        
        if not os.path.exists(audio_path):
            raise HTTPException(status_code=404, detail="Audio not found")
        
        return FileResponse(
            path=audio_path,
            media_type="audio/wav",
            filename=f"question_{audio_id}.wav"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Audio download error: {e}")
        raise HTTPException(status_code=500, detail="Failed to download audio")




# ======================== WEBSOCKET REAL-TIME AVATAR ENDPOINTS ========================

@app.websocket("/ws/avatar")
async def avatar_websocket(websocket: WebSocket):
    """WebSocket endpoint for real-time avatar streaming."""
    await websocket.accept()
    
    if not avatar_streamer:
        await websocket.close(code=1008, reason="Avatar streaming is not configured.")
        return

    try:
        # Start the D-ID stream
        source_image_url = settings.AVATAR_IMAGE_URL
        if not source_image_url:
            await websocket.close(code=1008, reason="Avatar source image URL is not configured.")
            return
            
        stream_info = await avatar_streamer.start_stream(source_image_url)
        
        if not stream_info or "stream_url" not in stream_info:
            await websocket.close(code=1011, reason="Failed to start avatar stream.")
            return

        # Forward D-ID stream to WebSocket client
        async with aiohttp.ClientSession() as session:
            async with session.get(stream_info["stream_url"]) as response:
                if response.status != 200:
                    await websocket.close(code=1011, reason="Failed to connect to avatar stream.")
                    return
                
                while True:
                    chunk = await response.content.read(4096)
                    if not chunk:
                        break
                    await websocket.send_bytes(chunk)

    except Exception as e:
        logger.error(f"Avatar WebSocket error: {e}")
    finally:
        if avatar_streamer:
            await avatar_streamer.close_stream()
        await websocket.close()

class AvatarSpeechRequest(BaseModel):
    text: str

# Add a text-to-avatar endpoint for testing
@app.post("/avatar/say", tags=["Avatar"])
async def avatar_say(request: AvatarSpeechRequest):
    """Makes the avatar speak the given text."""
    if not avatar_streamer:
        raise HTTPException(status_code=503, detail="Avatar streaming is not configured.")
    
    try:
        # Ensure stream is started
        if not avatar_streamer.stream_id:
            source_image_url = settings.AVATAR_IMAGE_URL
            if not source_image_url:
                 raise HTTPException(status_code=400, detail="Avatar source image URL not configured.")
            await avatar_streamer.start_stream(source_image_url)
            
        await avatar_streamer.send_text(request.text)
        return {"success": True, "message": "Text sent to avatar for speech."}
    except Exception as e:
        logger.error(f"Avatar speech error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ======================== LEGACY AND UTILITY ENDPOINTS ========================

def generate_avatar_prompt(score: float, strengths: str, weakness: str, ai_detected: bool) -> str:
    """Generate conversational prompt for avatar"""
    prompt = f"Your answer shows {strengths.lower()} "
    
    if weakness:
        prompt += f"but {weakness.lower()}. "
    
    if ai_detected:
        prompt += "Additionally, the response appears somewhat structured, which may indicate AI assistance. "
    
    prompt += "Keep practicing!"
    
    return prompt


def get_advanced_interview_manager():
    """Lazy load advanced interview manager on first use"""
    global advanced_interview
    if advanced_interview is None:
        try:
            advanced_interview = AdvancedInterviewManager()
            logger.info("Advanced interview manager initialized")
        except Exception as e:
            logger.error(f"Failed to initialize advanced interview manager: {e}")
    return advanced_interview


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
