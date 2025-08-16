#!/usr/bin/env python3
"""
Test script to verify that all modules work correctly.
Run this script to check if the application is properly set up.
"""

import sys
import os
import traceback
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported."""
    print("🔍 Testing module imports...")
    
    try:
        import config
        print("✅ config.py imported successfully")
    except Exception as e:
        print(f"❌ Failed to import config.py: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False
    
    try:
        import research_agent
        print("✅ research_agent.py imported successfully")
    except Exception as e:
        print(f"❌ Failed to import research_agent.py: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False
    
    try:
        import streamlit_ui
        print("✅ streamlit_ui.py imported successfully")
    except Exception as e:
        print(f"❌ Failed to import streamlit_ui.py: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False
    
    try:
        import app
        print("✅ app.py imported successfully")
    except Exception as e:
        print(f"❌ Failed to import app.py: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False
    
    return True

def test_config():
    """Test configuration values."""
    print("\n🔧 Testing configuration...")
    
    try:
        import config
        
        # Test constants
        assert hasattr(config, 'MODEL'), "MODEL not found in config"
        assert hasattr(config, 'MODEL_MINI'), "MODEL_MINI not found in config"
        assert hasattr(config, 'TOOLS'), "TOOLS not found in config"
        assert hasattr(config, 'DEVELOPER_MESSAGE'), "DEVELOPER_MESSAGE not found in config"
        
        # Test functions
        assert hasattr(config, 'get_clarification_prompt'), "get_clarification_prompt not found"
        assert hasattr(config, 'get_goals_prompt'), "get_goals_prompt not found"
        assert hasattr(config, 'get_report_prompt'), "get_report_prompt not found"
        
        print("✅ Configuration test passed")
        return True
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False

def test_research_agent():
    """Test ResearchAgent class initialization."""
    print("\n🤖 Testing ResearchAgent...")
    
    try:
        from research_agent import ResearchAgent
        
        # Test initialization without API key (should still work for testing)
        agent = ResearchAgent()
        assert hasattr(agent, 'client'), "ResearchAgent missing client attribute"
        assert hasattr(agent, 'generate_clarifying_questions'), "Missing generate_clarifying_questions method"
        assert hasattr(agent, 'conduct_research'), "Missing conduct_research method"
        
        # Test initialization with API key parameter
        agent_with_key = ResearchAgent(api_key="test_key")
        assert hasattr(agent_with_key, 'client'), "ResearchAgent with API key missing client attribute"
        
        print("✅ ResearchAgent test passed")
        return True
    except Exception as e:
        print(f"❌ ResearchAgent test failed: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        return False

def test_environment():
    """Test environment setup."""
    print("\n🌍 Testing environment...")
    
    # Check .env file (optional now since users can input API key in UI)
    env_file = Path(".env")
    if env_file.exists():
        try:
            from dotenv import load_dotenv
            load_dotenv()
            
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                print("✅ OpenAI API key found in .env file (optional)")
            else:
                print("⚠️  .env file exists but OPENAI_API_KEY not found")
        except Exception as e:
            print(f"⚠️  .env file exists but couldn't be loaded: {e}")
            print(f"Traceback: {traceback.format_exc()}")
    else:
        print("ℹ️  No .env file found (this is fine - users can input API key in the UI)")
    
    print("ℹ️  Users will input their API key in the Streamlit interface")
    return True

def main():
    """Main test function."""
    print("🧪 Deep Research Agent - Module Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_config,
        test_research_agent,
        test_environment
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nTo start the Streamlit app, run:")
        print("  streamlit run app.py")
        print("  or")
        print("  python run_app.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
