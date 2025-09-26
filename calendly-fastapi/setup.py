#!/usr/bin/env python3
"""
Setup script for Calendly FastAPI application
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path


def run_command(command, check=True):
    """Run a shell command"""
    print(f"Running: {command}")
    result = subprocess.run(command, shell=True, check=check)
    return result.returncode == 0


def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")


def create_virtual_environment():
    """Create a virtual environment"""
    if not os.path.exists("venv"):
        print("Creating virtual environment...")
        run_command(f"{sys.executable} -m venv venv")
        print("✓ Virtual environment created")
    else:
        print("✓ Virtual environment already exists")


def install_dependencies():
    """Install Python dependencies"""
    print("Installing dependencies...")
    
    # Determine the correct pip path
    if os.name == 'nt':  # Windows
        pip_path = "venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        pip_path = "venv/bin/pip"
    
    run_command(f"{pip_path} install --upgrade pip")
    run_command(f"{pip_path} install -r requirements.txt")
    print("✓ Dependencies installed")


def setup_environment():
    """Setup environment file"""
    if not os.path.exists(".env"):
        if os.path.exists("env.example"):
            shutil.copy("env.example", ".env")
            print("✓ Environment file created from example")
            print("⚠️  Please edit .env file with your configuration")
        else:
            print("⚠️  No env.example found, please create .env manually")
    else:
        print("✓ Environment file already exists")


def setup_database():
    """Setup database migrations"""
    print("Setting up database migrations...")
    
    # Determine the correct alembic path
    if os.name == 'nt':  # Windows
        alembic_path = "venv\\Scripts\\alembic"
    else:  # Unix/Linux/macOS
        alembic_path = "venv/bin/alembic"
    
    # Check if migrations need to be initialized
    if not os.path.exists("migrations/versions"):
        os.makedirs("migrations/versions", exist_ok=True)
    
    # Create initial migration if none exist
    if not os.listdir("migrations/versions"):
        print("Creating initial migration...")
        run_command(f"{alembic_path} revision --autogenerate -m 'Initial migration'")
    
    print("✓ Database migrations ready")
    print("⚠️  Run 'alembic upgrade head' to apply migrations to your database")


def main():
    """Main setup function"""
    print("🚀 Setting up Calendly FastAPI application...\n")
    
    check_python_version()
    create_virtual_environment()
    install_dependencies()
    setup_environment()
    setup_database()
    
    print("\n✅ Setup completed successfully!")
    print("\n📝 Next steps:")
    print("1. Edit .env file with your configuration")
    print("2. Set up your Neon database")
    print("3. Run: alembic upgrade head (to apply database migrations)")
    print("4. Run: uvicorn app.main:app --reload (to start the application)")
    print("\n📖 See README.md for detailed instructions")


if __name__ == "__main__":
    main()
