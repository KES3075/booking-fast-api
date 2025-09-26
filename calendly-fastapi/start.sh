#!/bin/bash

# Calendly FastAPI Quick Start Script

echo "🚀 Starting Calendly FastAPI application..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup.py first."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found. Please create it from env.example"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if database migrations are applied
echo "🔍 Checking database migrations..."
alembic current

echo "📊 Starting application with uvicorn..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
