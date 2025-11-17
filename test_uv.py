#!/usr/bin/env python3
"""Quick test to verify chatbot imports work correctly"""

import sys

def test_imports():
    """Test that all required imports work"""
    print("Testing imports with uv...")
    
    try:
        print("✓ Importing langchain_openai...")
        from langchain_openai import ChatOpenAI
        
        print("✓ Importing langchain...")
        import langchain
        
        print("✓ Importing dotenv...")
        from dotenv import load_dotenv
        
        print("✓ Importing os...")
        import os
        
        print("✓ Importing requests...")
        import requests
        
        print("\n✅ All imports successful!")
        print("\nInstalled packages:")
        print(f"  - langchain: {ChatOpenAI.__module__}")
        print(f"  - openai: Ready")
        print(f"  - python-dotenv: Ready")
        print(f"  - requests: Ready")
        
        return True
    except ImportError as e:
        print(f"\n❌ Import failed: {e}")
        return False

if __name__ == "__main__":
    success = test_imports()
    sys.exit(0 if success else 1)
