# Getting Started with Groq Free API

## What is Groq?

Groq provides **free access** to powerful AI models through their Groq Cloud console:
- ✅ **Free** — No credit card required for free tier
- ⚡ **Fast** — Optimized inference engine
- 🤖 **Multiple Models** — LLaMA, Mixtral, Gemma, etc.
- 🔄 **Rate Limited** — Fair usage policy (plenty for learning/testing)

## Step 1: Get Your Groq API Key

1. **Visit Groq Console:**
   - Go to: https://console.groq.com/keys
   - Sign up with email or Google

2. **Create API Key:**
   - Click **"Create API Key"**
   - Copy the key (looks like: `gsk_...`)
   - Save it securely

3. **Add to .env file:**
   ```env
   GROQ_API_KEY=gsk_your_api_key_here
   ```

## Step 2: Available Models

You can use any of these free models with Groq:

```python
# Fast and efficient
"mixtral-8x7b-32768"       # Recommended (fast, good quality)

# Other options
"llama-2-70b-chat"         # LLaMA 2
"llama-3-8b-instant"       # Fast LLaMA 3
"llama-3-70b-8192"         # Larger LLaMA 3
"gemma-7b-it"              # Google's Gemma
```

## Step 3: Test Your Setup

```bash
# Method 1: With UV
python -m uv run chatbot.py

# Method 2: Direct
python chatbot.py

# Method 3: With batch file
.\uv.bat run chatbot.py
```

## Step 4: First Chat

Once running, try:
```
You: What is artificial intelligence?
Bot: [Response from Groq's AI]
```

## Groq vs OpenAI

| Feature | Groq | OpenAI |
|---------|------|--------|
| **Cost** | Free | Paid (after free trial) |
| **Models** | LLaMA, Mixtral, Gemma | GPT-3.5, GPT-4 |
| **Speed** | Very Fast | Fast |
| **Quality** | Good | Excellent |
| **Best For** | Learning, testing | Production |

## Troubleshooting

### Error: "GROQ_API_KEY not found"
**Solution:** Make sure you added it to `.env`:
```env
GROQ_API_KEY=gsk_your_actual_key
```

### Error: "Invalid API key"
**Solution:**
1. Check the key is correct (no extra spaces)
2. Verify at: https://console.groq.com/keys
3. Re-generate if necessary

### Slow responses
**Solution:**
- This is normal for free tier
- Try smaller models: `llama-3-8b-instant`
- Groq API is still faster than most alternatives

### Rate limit exceeded
**Solution:**
- Wait a few minutes
- Free tier has limits (~30-50 requests/minute)
- Perfect for learning/testing

## Example Code

```python
from langchain_groq import ChatGroq

# Create chatbot
llm = ChatGroq(
    api_key="gsk_your_key",
    model="mixtral-8x7b-32768",
    temperature=0.7,
    max_tokens=1024
)

# Use it
from langchain_core.messages import HumanMessage
response = llm.invoke([HumanMessage(content="Hello!")])
print(response.content)
```

## Resources

- [Groq Console](https://console.groq.com)
- [Groq API Documentation](https://console.groq.com/docs)
- [LangChain Groq Integration](https://python.langchain.com/en/latest/integrations/groq.html)

## Next Steps

1. ✅ Get Groq API key
2. ✅ Add to `.env` file
3. ✅ Run chatbot with `python -m uv run chatbot.py`
4. ✅ Enjoy free AI! 🚀

---

**Happy chatting with Groq! 🚀**
