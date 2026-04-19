@echo off
echo.
echo 🚀 AI Interview Evaluator - Installation Script (Windows)
echo =========================================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.11+
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo ✓ Found Python %PYTHON_VERSION%
echo.

REM Check Node
echo Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed. Please install Node.js 18+
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('node --version') do set NODE_VERSION=%%i
echo ✓ Found Node %NODE_VERSION%
echo.

REM Backend Setup
echo.
echo 📦 Setting up Backend...
cd backend

if not exist "venv" (
    echo    Creating virtual environment...
    python -m venv venv
)

REM Activate venv
call venv\Scripts\activate.bat

REM Install dependencies
echo    Installing Python dependencies...
pip install -q -r requirements.txt

REM Create .env if not exists
if not exist ".env" (
    echo    Creating .env from template...
    copy .env.example .env >nul
    echo    ⚠️  Remember to update .env with your Vidnoz API keys
)

cd ..

REM Frontend Setup
echo.
echo 🎨 Setting up Frontend...
cd frontend

echo    Installing Node dependencies...
call npm install --silent

REM Create .env if not exists
if not exist ".env" (
    echo    Creating .env from template...
    copy .env.example .env >nul
)

cd ..

REM Summary
echo.
echo ✅ Setup Complete!
echo.
echo Next steps:
echo 1. Backend:  cd backend ^&^& venv\Scripts\activate.bat ^&^& uvicorn main:app --reload
echo 2. Frontend: cd frontend ^&^& npm run dev
echo.
echo Then open: http://localhost:5173
echo.
echo Optional: Use Docker Compose
echo   docker-compose up --build
echo.
pause
