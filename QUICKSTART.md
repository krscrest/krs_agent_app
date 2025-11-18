# Quick Start Guide: Azure AI Foundry + Anthropic Claude Sonnet

Get started with Anthropic's Claude Sonnet via Azure AI Foundry in just a few minutes!

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Dependencies

```bash
pip install azure-ai-inference azure-core python-dotenv
```

### Step 2: Set Your Credentials

```bash
export AZURE_AI_ENDPOINT="https://your-resource.inference.ml.azure.com"
export AZURE_AI_API_KEY="your-api-key-here"
```

### Step 3: Run Your First Request

Create a file `test_claude.py`:

```python
from azure_anthropic_sonnet_sample import AzureAnthropicSonnetClient

# Initialize client
client = AzureAnthropicSonnetClient()

# Send a message
messages = [
    {"role": "user", "content": "Hello! Tell me a fun fact about Python programming."}
]

# Get response
response = client.chat(messages)
print(response)
```

Run it:

```bash
python test_claude.py
```

## 📚 More Examples

### Streaming Response

```python
for chunk in client.chat_stream(messages):
    print(chunk, end="", flush=True)
```

### With System Prompt

```python
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Explain what a decorator is in Python."}
]
response = client.chat(messages, temperature=0.5)
```

### Multi-turn Conversation

```python
messages = [
    {"role": "user", "content": "What is recursion?"},
    {"role": "assistant", "content": "Recursion is when a function calls itself..."},
    {"role": "user", "content": "Can you show an example?"}
]
response = client.chat(messages)
```

## 🎯 Common Use Cases

### Code Generation

```python
messages = [
    {"role": "system", "content": "You are an expert Python developer."},
    {"role": "user", "content": "Write a function to find prime numbers up to n."}
]
response = client.chat(messages, temperature=0.3, max_tokens=500)
```

### Creative Writing

```python
messages = [
    {"role": "user", "content": "Write a short story about AI in 100 words."}
]
response = client.chat(messages, temperature=0.9, max_tokens=300)
```

### Question Answering

```python
messages = [
    {"role": "system", "content": "You are a knowledgeable assistant. Provide accurate, concise answers."},
    {"role": "user", "content": "What is the difference between REST and GraphQL?"}
]
response = client.chat(messages, temperature=0.4, max_tokens=400)
```

## ⚙️ Parameter Tuning

| Parameter | Low Value (0.0-0.3) | Medium Value (0.4-0.7) | High Value (0.8-1.0) |
|-----------|---------------------|------------------------|---------------------|
| **Temperature** | Deterministic, factual | Balanced | Creative, diverse |
| **Best For** | Code, facts, math | General conversation | Stories, brainstorming |

**Max Tokens**: 
- Short answers: 100-300
- Medium responses: 300-800
- Long content: 800-2000
- Very long: 2000-4096

## 🔧 Troubleshooting

**"Authentication failed"**
→ Check your `AZURE_AI_ENDPOINT` and `AZURE_AI_API_KEY`

**"Model not found"**
→ Ensure Claude is deployed in your Azure AI Foundry project

**"Module not found"**
→ Run `pip install -r requirements.txt`

## 📖 Full Documentation

For comprehensive documentation, see [AZURE_ANTHROPIC_GUIDE.md](AZURE_ANTHROPIC_GUIDE.md)

## 🔗 Helpful Links

- [Azure AI Foundry](https://ai.azure.com/)
- [Full Sample Code](azure_anthropic_sonnet_sample.py)
- [Azure AI Inference SDK Docs](https://learn.microsoft.com/python/api/overview/azure/ai-inference-readme)

---

**Ready to build?** Run the full example:

```bash
python azure_anthropic_sonnet_sample.py
```
