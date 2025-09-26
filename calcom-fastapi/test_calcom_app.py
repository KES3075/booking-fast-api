#!/usr/bin/env python3
"""
Test script to run the Cal.com FastAPI app
"""

import os
import sys
from pathlib import Path

# Add the current directory to the Python path
sys.path.insert(0, str(Path(__file__).parent))

# Set environment variables for testing
os.environ["DATABASE_URL"] = "postgresql+asyncpg://test:test@localhost:5432/calcom_test_db"
os.environ["DATABASE_URL_SYNC"] = "postgresql://test:test@localhost:5432/calcom_test_db"
os.environ["CALCOM_API_KEY"] = "test_api_key"
os.environ["SECRET_KEY"] = "calcom-test-secret-key"
os.environ["ENVIRONMENT"] = "development"
os.environ["DEBUG"] = "True"
os.environ["LOG_LEVEL"] = "INFO"

if __name__ == "__main__":
    import uvicorn
    from app.main import app
    
    print("🚀 Starting Cal.com FastAPI application in test mode...")
    print("📝 Note: Database connections will be mocked if not available")
    print("🌐 Access the API docs at: http://localhost:8001/docs")
    print("🔗 Access the API at: http://localhost:8001/api/v1/")
    print("📊 Compare APIs at: http://localhost:8001/api-comparison")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )
