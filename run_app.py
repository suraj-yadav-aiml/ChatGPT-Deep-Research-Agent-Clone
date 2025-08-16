#!/usr/bin/env python3
"""
Launcher script for the Deep Research Agent Streamlit app.
This script provides a simple way to run the application with proper error handling.
"""

import os
import sys
import subprocess
import traceback
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    try:
        import streamlit
        import openai
        import dotenv
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        print("Please install dependencies with: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists (optional now)."""
    env_file = Path(".env")
    if env_file.exists():
        try:
            from dotenv import load_dotenv
            load_dotenv()
            
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                print("ℹ️  Found .env file with API key (optional)")
            else:
                print("ℹ️  Found .env file but no API key")
        except Exception as e:
            print(f"⚠️  .env file exists but couldn't be loaded: {e}")
            print(f"Traceback: {traceback.format_exc()}")
    else:
        print("ℹ️  No .env file found (users will input API key in the UI)")
    
    return True

def main():
    """Main launcher function."""
    print("🔍 Deep Research Agent - Streamlit App Launcher")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check environment
    if not check_env_file():
        sys.exit(1)
    
    print("✅ All checks passed!")
    print("🚀 Starting Streamlit app...")
    print("📱 The app will open in your browser at http://localhost:8501")
    print("🔑 Users will input their OpenAI API key in the app interface")
    print("⏹️  Press Ctrl+C to stop the app")
    print("-" * 50)
    
    try:
        # Run the Streamlit app
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except Exception as e:
        print(f"❌ Error running app: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        sys.exit(1)

if __name__ == "__main__":
    main()
