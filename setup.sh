#!/bin/bash

# AI Interview Evaluator - Complete Setup Script

echo "🚀 AI Interview Evaluator - Installation Script"
echo "================================================"

# Check Python
echo "✓ Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found Python $PYTHON_VERSION"

# Check Node
echo "✓ Checking Node.js installation..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+"
    exit 1
fi

NODE_VERSION=$(node --version)
echo "   Found Node $NODE_VERSION"

# Backend Setup
echo ""
echo "📦 Setting up Backend..."
cd backend

# Virtual environment
if [ ! -d "venv" ]; then
    echo "   Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies
echo "   Installing Python dependencies..."
pip install -q -r requirements.txt

# Create .env if not exists
if [ ! -f ".env" ]; then
    echo "   Creating .env from template..."
    cp .env.example .env
    echo "   ⚠️  Remember to update .env with your Vidnoz API keys"
fi

cd ..

# Frontend Setup
echo ""
echo "🎨 Setting up Frontend..."
cd frontend

# Install dependencies
echo "   Installing Node dependencies..."
npm install -q

# Create .env if not exists
if [ ! -f ".env" ]; then
    echo "   Creating .env from template..."
    cp .env.example .env
fi

cd ..

# Summary
echo ""
echo "✅ Setup Complete!"
echo ""
echo "Next steps:"
echo "1. Backend:  cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo "2. Frontend: cd frontend && npm run dev"
echo ""
echo "Then open: http://localhost:5173"
echo ""
echo "Optional: Use Docker Compose"
echo "  docker-compose up --build"
