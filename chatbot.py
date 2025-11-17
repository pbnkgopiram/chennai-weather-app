from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

def create_chatbot_llm():
    """Initialize the GenAI chatbot using LangChain with Groq (Free API)"""
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in .env file. Please add it.")
    
    # Initialize the LLM (Language Model) with Groq
    # Groq offers free access to latest models like Llama, Mixtral, and Gemma
    # List of available models: https://console.groq.com/docs/models
    llm = ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",  # Latest Llama model from Groq (2024)
        temperature=0.7,  # Controls randomness (0 = deterministic, 1 = very random)
        max_tokens=1024,
        groq_api_key=api_key
    )
    
    return llm

def chat_with_bot():
    """Main chat loop with message history"""
    print("\n" + "="*60)
    print("         🤖 Welcome to GenAI Chatbot powered by LangChain + Groq")
    print("="*60)
    print("\nType 'exit' or 'quit' to end the conversation.")
    print("Type 'clear' to clear conversation history.\n")
    
    try:
        llm = create_chatbot_llm()
    except ValueError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Error initializing chatbot: {e}")
        print("\nMake sure you have:")
        print("1. Groq API key in .env file: GROQ_API_KEY=your_key")
        print("   Get one free at: https://console.groq.com/keys")
        print("2. Installed required packages: python -m uv sync")
        return
    
    # Store conversation history
    messages = []
    system_prompt = "You are a helpful and friendly AI assistant."
    
    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            # Handle commands
            if user_input.lower() in ['exit', 'quit']:
                print("\nBot: Goodbye! Thanks for chatting with me. 👋")
                break
            elif user_input.lower() == 'clear':
                messages = []
                print("Bot: Conversation history cleared.")
                continue
            elif not user_input:
                print("Bot: Please enter a message.")
                continue
            
            # Add user message to history
            messages.append(HumanMessage(content=user_input))
            
            # Get response from the bot
            response = llm.invoke(messages)
            
            # Add bot response to history
            messages.append(response)
            
            print(f"\nBot: {response.content}")
            
        except KeyboardInterrupt:
            print("\n\nBot: Conversation interrupted. Goodbye! 👋")
            break
        except Exception as e:
            print(f"\nBot: Error - {e}")
            print("Please check your API key and try again.")

if __name__ == "__main__":
    chat_with_bot()
