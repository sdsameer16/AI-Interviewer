"""
Comprehensive Verification Script
Checks that frontend + backend integration is working
"""

import os
import sys
import json
from pathlib import Path
from datetime import datetime

def print_header(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def check_mark(passed, message):
    symbol = "✓" if passed else "✗"
    color = "\033[92m" if passed else "\033[91m"
    reset = "\033[0m"
    print(f"{color}{symbol}{reset} {message}")
    return passed

def check_file_exists(path, description):
    exists = os.path.exists(path)
    check_mark(exists, f"{description}: {path}")
    return exists

def check_directory_exists(path, description):
    exists = os.path.isdir(path)
    check_mark(exists, f"{description}: {path}")
    return exists

def main():
    print_header("AI INTERVIEWER - FRONTEND + BACKEND INTEGRATION CHECK")
    
    all_passed = True
    root_dir = Path(__file__).parent
    
    # Check 1: Backend Structure
    print_header("1. BACKEND STRUCTURE")
    all_passed &= check_directory_exists(f"{root_dir}/backend", "Backend directory")
    all_passed &= check_directory_exists(f"{root_dir}/backend/ml", "ML modules directory")
    all_passed &= check_file_exists(f"{root_dir}/backend/main.py", "Backend main.py")
    all_passed &= check_file_exists(f"{root_dir}/backend/requirements.txt", "Backend requirements.txt")
    all_passed &= check_file_exists(f"{root_dir}/backend/.env", "Backend .env config")
    
    # Check 2: ML Modules
    print_header("2. ML MODULES")
    ml_files = [
        "avatar_pipeline.py",
        "tts_generator.py",
        "sadtalker_generator.py",
        "wav2lip_processor.py",
        "evaluator.py",
        "ai_detector.py"
    ]
    for ml_file in ml_files:
        all_passed &= check_file_exists(f"{root_dir}/backend/ml/{ml_file}", f"ML module: {ml_file}")
    
    # Check 3: Frontend Structure
    print_header("3. FRONTEND STRUCTURE")
    all_passed &= check_directory_exists(f"{root_dir}/frontend", "Frontend directory")
    all_passed &= check_file_exists(f"{root_dir}/frontend/package.json", "Frontend package.json")
    all_passed &= check_file_exists(f"{root_dir}/frontend/vite.config.js", "Frontend Vite config")
    all_passed &= check_directory_exists(f"{root_dir}/frontend/src/components", "Frontend components")
    
    # Check 4: Frontend Components
    print_header("4. FRONTEND COMPONENTS")
    components = [
        "InterviewEvaluator.jsx",
        "EvaluationForm.jsx",
        "EvaluationResult.jsx",
        "VoiceRecorder.jsx",
        "AvatarVideoDisplay.jsx",
        "AvatarResponse.jsx"
    ]
    for component in components:
        all_passed &= check_file_exists(
            f"{root_dir}/frontend/src/components/{component}",
            f"Component: {component}"
        )
    
    # Check 5: Avatar Assets
    print_header("5. AVATAR ASSETS")
    avatar_path = f"{root_dir}/backend/assets/avatar_face.jpeg"
    avatar_png = f"{root_dir}/backend/assets/avatar_face.png"
    has_avatar = check_file_exists(avatar_path, "Avatar (JPEG)") or check_file_exists(avatar_png, "Avatar (PNG)")
    all_passed &= has_avatar
    
    # Check 6: Output Directories
    print_header("6. OUTPUT DIRECTORIES")
    all_passed &= check_directory_exists(f"{root_dir}/backend/outputs/videos", "Videos output directory")
    
    # Check 7: Documentation
    print_header("7. DOCUMENTATION")
    docs = [
        "backend/QUICKSTART.md",
        "backend/AVATAR_SETUP.md",
        "backend/PRODUCTION_MODELS.md",
        "backend/API_CHEATSHEET.md",
        "backend/IMPLEMENTATION_SUMMARY.md",
        "FRONTEND_BACKEND_INTEGRATION.md"
    ]
    for doc in docs:
        all_passed &= check_file_exists(f"{root_dir}/{doc}", f"Doc: {doc}")
    
    # Check 8: Environment Configuration
    print_header("8. ENVIRONMENT CONFIGURATION")
    try:
        env_path = f"{root_dir}/backend/.env"
        with open(env_path, 'r') as f:
            env_content = f.read()
            has_api_host = "API_HOST" in env_content
            has_api_port = "API_PORT" in env_content
            has_avatar_path = "AVATAR_FACE_PATH" in env_content
            has_output_dir = "AVATAR_OUTPUT_DIR" in env_content
            
            check_mark(has_api_host, ".env contains API_HOST")
            check_mark(has_api_port, ".env contains API_PORT")
            check_mark(has_avatar_path, ".env contains AVATAR_FACE_PATH")
            check_mark(has_output_dir, ".env contains AVATAR_OUTPUT_DIR")
            
            all_passed &= (has_api_host and has_api_port and has_avatar_path and has_output_dir)
    except Exception as e:
        check_mark(False, f".env configuration: {e}")
        all_passed = False
    
    # Check 9: Python Dependencies
    print_header("9. PYTHON DEPENDENCIES")
    try:
        import fastapi
        check_mark(True, "FastAPI installed")
        
        import torch
        check_mark(True, "PyTorch installed")
        
        import pyttsx3
        check_mark(True, "pyttsx3 (TTS) installed")
        
        try:
            import cv2
            check_mark(True, "OpenCV installed")
        except:
            check_mark(False, "OpenCV not installed (optional)")
            
    except ImportError as e:
        check_mark(False, f"Missing Python dependency: {e}")
        all_passed = False
    
    # Check 10: Node/npm Dependencies
    print_header("10. NODE/NPM DEPENDENCIES")
    frontend_node_modules = f"{root_dir}/frontend/node_modules"
    if os.path.isdir(frontend_node_modules):
        check_mark(True, "Node modules installed for frontend")
    else:
        check_mark(False, "Node modules NOT installed (run: cd frontend && npm install)")
        all_passed = False
    
    # Summary
    print_header("SUMMARY")
    
    if all_passed:
        print("\n✓ All checks passed! System is ready.\n")
        print("Next steps:")
        print("  1. Terminal 1: cd backend && python -m uvicorn backend.main:app --reload")
        print("  2. Terminal 2: cd frontend && npm run dev")
        print("  3. Open: http://localhost:5173")
        print("\nFor detailed guide, see: FRONTEND_BACKEND_INTEGRATION.md\n")
        return 0
    else:
        print("\n✗ Some checks failed. Please review and fix above issues.\n")
        print("Common fixes:")
        print("  • Install backend deps: pip install -r backend/requirements.txt")
        print("  • Create avatar: cd backend && python setup_avatar.py")
        print("  • Install frontend deps: cd frontend && npm install")
        print("\nFor help, see: FRONTEND_BACKEND_INTEGRATION.md\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
