#!/usr/bin/env python3
"""
Quick interactive test for the Groq chatbot
"""

import sys
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

def quick_chat_test():
    """Quick chat test with a few exchanges"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("❌ GROQ_API_KEY not found in .env")
        return
    
    llm = ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=1024,
        groq_api_key=api_key
    )
    
    messages = []
    
    print("\n" + "="*60)
    print("         🤖 Groq Chatbot - Quick Test")
    print("="*60)
    print("\nType your messages (type 'exit' or 'quit' to end):\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            if user_input.lower() in ['exit', 'quit']:
                print("\nBot: Goodbye! 👋")
                break
            
            messages.append(HumanMessage(content=user_input))
            response = llm.invoke(messages)
            messages.append(response)
            
            print(f"\nBot: {response.content}\n")
            
        except KeyboardInterrupt:
            print("\n\nBot: Conversation ended. Goodbye! 👋")
            break
        except Exception as e:
            print(f"\nBot: Error - {e}\n")

if __name__ == "__main__":
    quick_chat_test()
