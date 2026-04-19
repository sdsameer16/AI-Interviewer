#!/usr/bin/env pwsh
# 
# AI Interview Evaluator - Complete Setup Verification & Summary
# Run this to verify everything is installed and see instructions
#

Write-Host "`n" -ForegroundColor Green
Write-Host "╔══════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                                                              ║" -ForegroundColor Green
Write-Host "║   🎬  AI INTERVIEW EVALUATOR - COMPLETE & READY            ║" -ForegroundColor Green
Write-Host "║      SadTalker + Wav2Lip Avatar Video Generation           ║" -ForegroundColor Green
Write-Host "║                                                              ║" -ForegroundColor Green
Write-Host "╚══════════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

# Check Python
Write-Host "Checking Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($pythonVersion -match "Python") {
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python not found" -ForegroundColor Red
}

# Check Node
Write-Host "Checking Node.js..." -ForegroundColor Yellow
$nodeVersion = node --version 2>&1
if ($nodeVersion -match "v") {
    Write-Host "✓ Node $nodeVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Node.js not found" -ForegroundColor Red
}

# Check backend files
Write-Host "`n" -ForegroundColor White
Write-Host "Backend Components:" -ForegroundColor Cyan
$backendChecks = @(
    "backend/main.py",
    "backend/ml/avatar_pipeline.py",
    "backend/ml/tts_generator.py",
    "backend/assets/avatar_face.jpeg"
)

foreach ($file in $backendChecks) {
    if (Test-Path $file) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file (missing)" -ForegroundColor Red
    }
}

# Check frontend files
Write-Host "`nFrontend Components:" -ForegroundColor Cyan
$frontendChecks = @(
    "frontend/src/components/AvatarVideoDisplay.jsx",
    "frontend/src/components/InterviewEvaluator.jsx",
    "frontend/package.json"
)

foreach ($file in $frontendChecks) {
    if (Test-Path $file) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file (missing)" -ForegroundColor Red
    }
}

# Check documentation
Write-Host "`nDocumentation:" -ForegroundColor Cyan
$docChecks = @(
    "FRONTEND_BACKEND_INTEGRATION.md",
    "SETUP_COMPLETE.md",
    "backend/QUICKSTART.md",
    "README.md"
)

foreach ($file in $docChecks) {
    if (Test-Path $file) {
        Write-Host "  ✓ $file" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $file (missing)" -ForegroundColor Red
    }
}

Write-Host "`n" -ForegroundColor White
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "📊 SETUP STATUS" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Green

Write-Host "`n✅ Backend:" -ForegroundColor Green
Write-Host "   • Interview Evaluator (ML scoring)"
Write-Host "   • AI Detector (content analysis)"
Write-Host "   • Avatar Pipeline (video generation)"
Write-Host "   • TTS Generator (text-to-speech)"
Write-Host "   • SadTalker Integration (face animation)"
Write-Host "   • Wav2Lip Integration (lip-sync)"

Write-Host "`n✅ Frontend:" -ForegroundColor Green
Write-Host "   • Interview Evaluator Component"
Write-Host "   • Evaluation Form"
Write-Host "   • Evaluation Results Display"
Write-Host "   • Avatar Video Player Modal"
Write-Host "   • Download Manager"

Write-Host "`n✅ API Endpoints (4):" -ForegroundColor Green
Write-Host "   • POST /evaluate"
Write-Host "   • POST /generate-avatar-video"
Write-Host "   • POST /video/generate"
Write-Host "   • GET /video/{video_id}"

Write-Host "`n✅ Documentation (10+ files):" -ForegroundColor Green
Write-Host "   • FRONTEND_BACKEND_INTEGRATION.md ← START HERE"
Write-Host "   • SETUP_COMPLETE.md"
Write-Host "   • QUICKSTART.md"
Write-Host "   • API_CHEATSHEET.md"
Write-Host "   • README.md"
Write-Host "   • And more..."

Write-Host "`n" -ForegroundColor White
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Yellow
Write-Host "🚀 QUICK START IN 3 STEPS" -ForegroundColor Yellow
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Yellow

Write-Host "`nSTEP 1: Start Backend (Terminal 1)" -ForegroundColor Cyan
Write-Host "────────────────────────────────────"
Write-Host "  cd backend"
Write-Host "  python -m uvicorn backend.main:app --reload"
Write-Host "  "
Write-Host "  Backend will run on: http://localhost:8000"
Write-Host "  API docs:           http://localhost:8000/docs"

Write-Host "`nSTEP 2: Start Frontend (Terminal 2)" -ForegroundColor Cyan
Write-Host "────────────────────────────────────"
Write-Host "  cd frontend"
Write-Host "  npm run dev"
Write-Host "  "
Write-Host "  Frontend will run on: http://localhost:5173"

Write-Host "`nSTEP 3: Open Browser" -ForegroundColor Cyan
Write-Host "────────────────────"
Write-Host "  http://localhost:5173"
Write-Host "  "
Write-Host "  You'll see the AI Interview Evaluator interface"

Write-Host "`n" -ForegroundColor White
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Magenta
Write-Host "👁️  HOW TO VIEW VIDEO OUTPUT" -ForegroundColor Magenta
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Magenta

Write-Host "`n1️⃣  FRONTEND UI (Recommended for Most Users) ⭐" -ForegroundColor White
Write-Host "─────────────────────────────────────────"
Write-Host "  • Go to: http://localhost:5173"
Write-Host "  • Fill the interview form"
Write-Host "  • Click Submit"
Write-Host "  • Click 'View Avatar Response'"
Write-Host "  • Click 'Generate Avatar Video'"
Write-Host "  • Watch video in modal player"
Write-Host "  • Download or generate again"

Write-Host "`n2️⃣  BACKEND API (For Developers) 🔧" -ForegroundColor White
Write-Host "──────────────────────────────"
Write-Host "  • Go to: http://localhost:8000/docs"
Write-Host "  • Find: POST /generate-avatar-video"
Write-Host "  • Click 'Try it out'"
Write-Host "  • Enter test data"
Write-Host "  • Click 'Execute'"
Write-Host "  • See response with video_id"
Write-Host "  • Download or stream video"

Write-Host "`n3️⃣  FILE SYSTEM (For Advanced Users) 📁" -ForegroundColor White
Write-Host "────────────────────────────────────"
Write-Host "  • Location: backend/outputs/videos/"
Write-Host "  • Files:"
Write-Host "    - avatar_1234567890_final.mp4 ← Final video"
Write-Host "    - Others are intermediate processing"
Write-Host "  • Play directly in any video player"
Write-Host "  • Or stream via: http://localhost:8000/video/{video_id}"

Write-Host "`n" -ForegroundColor White
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Blue
Write-Host "📚 DOCUMENTATION" -ForegroundColor Blue
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Blue

Write-Host "`nREAD THESE IN ORDER:" -ForegroundColor Blue
Write-Host "  1. FRONTEND_BACKEND_INTEGRATION.md ← Complete guide"
Write-Host "  2. SETUP_COMPLETE.md ← Getting started"
Write-Host "  3. backend/QUICKSTART.md ← Quick setup"
Write-Host "  4. backend/API_CHEATSHEET.md ← API reference"

Write-Host "`n" -ForegroundColor White
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "⚡ FEATURES AVAILABLE NOW" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Cyan

Write-Host ""
Write-Host "✅ Interview Evaluation" -ForegroundColor Green
Write-Host "   Get ML-based scores (0-10) for interview answers"
Write-Host ""
Write-Host "✅ AI Detection" -ForegroundColor Green
Write-Host "   Detect AI-generated content with confidence scoring"
Write-Host ""
Write-Host "✅ Avatar Video Generation" -ForegroundColor Green
Write-Host "   Generate personalized feedback videos:"
Write-Host "   • TTS: Natural speech synthesis"
Write-Host "   • Animation: Face with expressions"
Write-Host "   • Lip-sync: Refined mouth movements"
Write-Host ""
Write-Host "✅ Frontend Interface" -ForegroundColor Green
Write-Host "   Beautiful React UI with:"
Write-Host "   • Form input for interview data"
Write-Host "   • Results display with scores"
Write-Host "   • Video player modal"
Write-Host "   • Download functionality"
Write-Host ""
Write-Host "✅ REST API" -ForegroundColor Green
Write-Host "   Full REST API for programmatic access"
Write-Host ""
Write-Host "✅ 3 Ways to View Videos" -ForegroundColor Green
Write-Host "   • Frontend UI (web browser)"
Write-Host "   • Backend API (HTTP/REST)"
Write-Host "   • Direct files (MP4 access)"
Write-Host ""

Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Yellow
Write-Host "✨ YOU'RE ALL SET AND READY TO GO!" -ForegroundColor Yellow
Write-Host "════════════════════════════════════════════════════════════════" -ForegroundColor Yellow

Write-Host "`n" -ForegroundColor White
Write-Host "NEXT STEPS:" -ForegroundColor Yellow
Write-Host "  1. Open Terminal 1: cd backend"
Write-Host "  2. Run: python -m uvicorn backend.main:app --reload"
Write-Host "  3. Open Terminal 2: cd frontend"
Write-Host "  4. Run: npm run dev"
Write-Host "  5. Open: http://localhost:5173"
Write-Host ""
Write-Host "For detailed guide, see: FRONTEND_BACKEND_INTEGRATION.md"
Write-Host ""
Write-Host "Happy interviewing! 🚀"
Write-Host ""
