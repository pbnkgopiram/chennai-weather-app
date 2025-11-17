#!/usr/bin/env python3
"""
Test script to verify Groq chatbot works
This script runs the chatbot in non-interactive mode
"""

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def test_groq_chatbot():
    """Test the Groq chatbot"""
    print("\n" + "="*60)
    print("🤖 Groq Chatbot Test")
    print("="*60)
    
    # Get API key
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ Error: GROQ_API_KEY not found in .env file")
        return False
    
    print(f"✓ API Key loaded (length: {len(api_key)} chars)")
    
    try:
        # Initialize Groq LLM
        print("\n⏳ Initializing Groq LLM with llama-3.3-70b-versatile...")
        llm = ChatGroq(
            api_key=api_key,
            model="llama-3.3-70b-versatile",
            temperature=0.7,
            max_tokens=500,
            groq_api_key=api_key
        )
        print("✓ LLM initialized successfully")
        
        # Test with a simple message
        print("\n📝 Sending test message: 'What is AI in one sentence?'")
        message = HumanMessage(content="What is AI in one sentence?")
        
        print("⏳ Waiting for response...")
        response = llm.invoke([message])
        
        print("\n✅ Success! Response received:")
        print("-" * 60)
        print(response.content)
        print("-" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print(f"\nTroubleshooting:")
        print("1. Check your Groq API key is correct")
        print("2. Verify the model name at: https://console.groq.com/docs/models")
        print("3. Ensure you have an active Groq account")
        return False

if __name__ == "__main__":
    success = test_groq_chatbot()
    if success:
        print("\n✨ Chatbot is ready to use!")
        print("Run: python -m uv run chatbot.py")
    else:
        print("\n⚠️ Please fix the issue above and try again")
