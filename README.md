# GenAI Chatbot with LangChain

A conversational AI chatbot built with **LangChain** and **OpenAI's GPT-3.5 Turbo** model. This chatbot maintains conversation memory and provides natural, intelligent responses.

## Features

- 🤖 **Conversational AI** powered by GPT-3.5 Turbo
- 💾 **Conversation Memory** — maintains context across messages
- 🔧 **LangChain Framework** — robust and extensible architecture
- 🌍 **Environment Variables** — secure API key management with `.env`
- ⚡ **Real-time Chat** — interactive command-line interface

## Prerequisites

- Python 3.8 or higher
- OpenAI API key (get one at [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys))
- Git (for version control)

## Setup Instructions

### 1. Clone or Navigate to the Project

```bash
cd c:\Users\gopir\AIcode
```

### 2. Create and Activate Virtual Environment

```powershell
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# If you get an execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually install:

```bash
pip install langchain openai python-dotenv requests
```

### 4. Configure OpenAI API Key

1. Get your API key from [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Open the `.env` file in your project
3. Replace `your_openai_api_key_here` with your actual API key:

```env
API_KEY=418a451ae5a6cf92e99a62f001216bb7
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

### 5. Run the Chatbot

```bash
python chatbot.py
```

## Usage

Once the chatbot starts, you can:

- **Chat normally** — Type any message and press Enter
- **Clear history** — Type `clear` to reset conversation memory
- **Exit** — Type `exit` or `quit` to end the chat

### Example Conversation

```
============================================================
         🤖 Welcome to GenAI Chatbot powered by LangChain
============================================================

Type 'exit' or 'quit' to end the conversation.
Type 'clear' to clear conversation history.

You: Hello! What's the capital of India?

Bot: The capital of India is New Delhi. It's the capital city and serves as the center of 
government and politics in India. New Delhi is located on the banks of the Yamuna River and 
is known for its historical monuments and government buildings.

You: Tell me about its history.

Bot: New Delhi has a fascinating history. It was designed and built by British architect 
Sir Edwin Lutyens during the British Raj in the early 20th century. The city was officially 
inaugurated as the capital of India on December 15, 1931, replacing Calcutta as the capital...

You: exit

Bot: Goodbye! Thanks for chatting with me. 👋
```

## Project Structure

```
c:\Users\gopir\AIcode\
├── chatbot.py              # Main chatbot script
├── chennai_weather.py      # Weather app (bonus)
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── .gitignore             # Git ignore rules
├── .venv/                 # Virtual environment
└── README.md              # This file
```

## Files

- **`chatbot.py`** — Main chatbot implementation with LangChain
- **`requirements.txt`** — Lists all Python package dependencies
- **`.env`** — Stores sensitive credentials (not committed to Git)
- **`.gitignore`** — Prevents `.env`, `.venv`, and other files from being committed

## Configuration Options

In `chatbot.py`, you can customize the chatbot by modifying these parameters:

```python
llm = ChatOpenAI(
    api_key=api_key,
    model="gpt-3.5-turbo",      # Model to use
    temperature=0.7,             # 0=deterministic, 1=creative
    max_tokens=500              # Maximum response length
)
```

### Temperature Explanation

- **0.0 to 0.3** — Very deterministic, predictable responses (best for factual Q&A)
- **0.5 to 0.7** — Balanced, natural conversations (recommended)
- **0.8 to 1.0** — Very creative, unpredictable (best for creative tasks)

## Troubleshooting

### Error: "OPENAI_API_KEY not found"

**Solution:** Make sure you've added your API key to the `.env` file:

```env
OPENAI_API_KEY=sk-your_actual_key_here
```

### Error: "Module 'openai' not found"

**Solution:** Install the required packages:

```bash
pip install -r requirements.txt
```

### Error: "Invalid API key"

**Solution:**
1. Check that your API key is correct (no extra spaces)
2. Verify the key is active at [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
3. Make sure you have API credits available

### Error: "RateLimitError"

**Solution:** You've hit OpenAI's rate limit. Wait a few moments before trying again.

## Advanced Features

### Extend the Chatbot

You can enhance the chatbot by:

1. **Adding custom prompts** — Modify the conversation system message
2. **Using different models** — Switch to `gpt-4` (requires access)
3. **Adding retrieval** — Integrate knowledge bases with LangChain's RAG
4. **Streaming responses** — Use callbacks for real-time output

### Example: Change System Prompt

```python
from langchain.chains import ConversationChain
from langchain.prompts import PromptTemplate

custom_prompt = PromptTemplate(
    input_variables=["history", "input"],
    template="""You are a helpful AI assistant specializing in Python programming.
History: {history}
Human: {input}
AI:"""
)

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    prompt=custom_prompt
)
```

## Security Notes

⚠️ **Important:**
- **Never commit `.env`** — It contains sensitive API keys
- **Use environment variables** — Don't hardcode secrets in code
- **Rotate API keys** — Periodically refresh your OpenAI API key
- **Monitor usage** — Check [https://platform.openai.com/account/usage](https://platform.openai.com/account/usage) to avoid unexpected charges

## API Costs

This chatbot uses OpenAI's paid API. Costs depend on:
- **Model** — gpt-3.5-turbo is cheaper than gpt-4
- **Tokens used** — Input and output tokens are charged separately
- **Usage** — Monitor your usage at [https://platform.openai.com/account/usage](https://platform.openai.com/account/usage)

## Git Commit and Push

After making changes, commit and push to GitHub:

```powershell
$env:PATH += ";C:\Program Files\Git\cmd"
git add .
git commit -m "Add GenAI chatbot with LangChain"
git push -u origin main
```

## Resources

- [LangChain Documentation](https://python.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [ChatOpenAI Guide](https://python.langchain.com/en/latest/modules/models/llms/integrations/openai.html)
- [Conversation Memory](https://python.langchain.com/en/latest/modules/memory/getting_started.html)

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review error messages carefully
3. Verify your OpenAI API key and credits
4. Check the [LangChain Discord](https://discord.gg/6admcJt8gr)

---

**Happy chatting! 🤖**
