# Azure AI Foundry - Anthropic Claude Sonnet API Sample

This repository contains a comprehensive Python sample demonstrating how to use the **Anthropic Claude Sonnet** model through **Azure AI Foundry** using the **Azure AI Model Router**.

## Overview

Azure AI Foundry provides access to various AI models, including Anthropic's Claude models. This sample shows how to:
- Set up authentication with Azure AI Foundry
- Use the Azure AI Model Router to access Claude Sonnet
- Implement chat completions with various configurations
- Handle streaming responses
- Manage multi-turn conversations

## Prerequisites

Before running this sample, you need:

1. **Azure Subscription**: An active Azure subscription
2. **Azure AI Foundry Access**: Access to Azure AI Foundry (formerly known as Azure AI Studio)
3. **Anthropic Claude Model Deployment**: The Claude Sonnet model must be deployed in your Azure AI Foundry project
4. **Python 3.8+**: Python 3.8 or higher installed on your system
5. **API Credentials**: Your Azure AI Foundry endpoint URL and API key

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/krscrest/krs_agent_app.git
cd krs_agent_app
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install azure-ai-inference azure-core python-dotenv
```

### 3. Configure Azure AI Foundry

#### Get Your Credentials

1. Go to [Azure AI Foundry](https://ai.azure.com/)
2. Navigate to your project
3. Go to **Settings** → **Project properties**
4. Copy your **Endpoint URL** and **API Key**

#### Set Environment Variables

You can set the required environment variables in one of two ways:

**Option A: Using export commands (Linux/Mac)**

```bash
export AZURE_AI_ENDPOINT="https://your-resource.inference.ml.azure.com"
export AZURE_AI_API_KEY="your-api-key-here"
```

**Option B: Using a .env file**

Create a `.env` file in the project root:

```env
AZURE_AI_ENDPOINT=https://your-resource.inference.ml.azure.com
AZURE_AI_API_KEY=your-api-key-here
```

**Option C: Windows (Command Prompt)**

```cmd
set AZURE_AI_ENDPOINT=https://your-resource.inference.ml.azure.com
set AZURE_AI_API_KEY=your-api-key-here
```

**Option D: Windows (PowerShell)**

```powershell
$env:AZURE_AI_ENDPOINT="https://your-resource.inference.ml.azure.com"
$env:AZURE_AI_API_KEY="your-api-key-here"
```

### 4. Deploy Claude Model in Azure AI Foundry

1. In Azure AI Foundry, navigate to **Model catalog**
2. Search for **Claude 3.5 Sonnet** (or other Claude models)
3. Click **Deploy** and follow the deployment wizard
4. Note the model name (e.g., `claude-3-5-sonnet-20241022`)

## Usage

### Running the Sample

The sample includes multiple examples demonstrating different use cases:

```bash
python azure_anthropic_sonnet_sample.py
```

This will run all five examples:
1. Simple chat completion
2. Multi-turn conversation
3. Streaming response
4. Code generation
5. Custom model selection

### Examples Included

#### Example 1: Simple Chat Completion

```python
from azure_anthropic_sonnet_sample import AzureAnthropicSonnetClient

client = AzureAnthropicSonnetClient()

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    },
    {
        "role": "user",
        "content": "What is Azure AI Foundry?"
    }
]

response = client.chat(messages, temperature=0.7, max_tokens=200)
print(response)
```

#### Example 2: Streaming Response

```python
client = AzureAnthropicSonnetClient()

messages = [
    {
        "role": "user",
        "content": "Write a haiku about cloud computing."
    }
]

for chunk in client.chat_stream(messages):
    print(chunk, end="", flush=True)
```

#### Example 3: Multi-turn Conversation

```python
client = AzureAnthropicSonnetClient()

messages = [
    {"role": "system", "content": "You are a Python expert."},
    {"role": "user", "content": "What are type hints?"},
    {"role": "assistant", "content": "Type hints in Python..."},
    {"role": "user", "content": "Show me an example."}
]

response = client.chat(messages)
print(response)
```

#### Example 4: Custom Model Configuration

```python
# Use a specific Claude model
client = AzureAnthropicSonnetClient(
    model_name="claude-3-5-sonnet-20241022"
)

# Or pass credentials directly
client = AzureAnthropicSonnetClient(
    endpoint="https://your-endpoint.inference.ml.azure.com",
    api_key="your-api-key",
    model_name="claude-3-5-sonnet-20241022"
)
```

## API Reference

### AzureAnthropicSonnetClient

The main client class for interacting with Claude Sonnet via Azure AI Foundry.

#### Constructor

```python
AzureAnthropicSonnetClient(
    endpoint: Optional[str] = None,
    api_key: Optional[str] = None,
    model_name: str = "claude-3-5-sonnet-20241022"
)
```

**Parameters:**
- `endpoint`: Azure AI Foundry endpoint URL (or use `AZURE_AI_ENDPOINT` env var)
- `api_key`: Azure AI Foundry API key (or use `AZURE_AI_API_KEY` env var)
- `model_name`: The Claude model to use

#### Methods

##### `chat()`

Send a chat completion request.

```python
chat(
    messages: List[Dict[str, str]],
    temperature: float = 0.7,
    max_tokens: int = 1024,
    top_p: float = 1.0,
    stream: bool = False
) -> str
```

**Parameters:**
- `messages`: List of message dictionaries with 'role' and 'content' keys
- `temperature`: Sampling temperature (0.0 to 1.0) - higher values make output more random
- `max_tokens`: Maximum number of tokens to generate
- `top_p`: Nucleus sampling parameter (0.0 to 1.0)
- `stream`: Whether to stream the response (not used in this method, use `chat_stream` instead)

**Returns:** The assistant's response as a string

##### `chat_stream()`

Send a streaming chat completion request.

```python
chat_stream(
    messages: List[Dict[str, str]],
    temperature: float = 0.7,
    max_tokens: int = 1024,
    top_p: float = 1.0
)
```

**Parameters:** Same as `chat()` method

**Yields:** Chunks of the assistant's response as they arrive

## Available Claude Models

Azure AI Foundry may provide access to various Claude models:

- `claude-3-5-sonnet-20241022` - Latest Claude 3.5 Sonnet (recommended)
- `claude-3-sonnet-20240229` - Claude 3 Sonnet
- `claude-3-opus-20240229` - Claude 3 Opus (most capable)
- `claude-3-haiku-20240307` - Claude 3 Haiku (fastest)

Check your Azure AI Foundry model catalog for available models and their specific names.

## Configuration Parameters

### Temperature

Controls randomness in the output:
- `0.0`: Deterministic, focused responses
- `0.3-0.5`: Good for code generation and factual content
- `0.7`: Balanced creativity and coherence (default)
- `0.9-1.0`: Maximum creativity for creative writing

### Max Tokens

The maximum number of tokens to generate:
- Typical range: 100-4096
- Default: 1024
- Consider your use case and cost implications

### Top P (Nucleus Sampling)

An alternative to temperature for controlling randomness:
- `1.0`: Consider all tokens (default)
- `0.1-0.9`: Focus on top probability tokens
- Use either temperature or top_p, not both

## Best Practices

1. **Security**: Never hardcode API keys. Always use environment variables or secure key vaults.

2. **Error Handling**: Implement proper error handling for API calls:
   ```python
   try:
       response = client.chat(messages)
   except Exception as e:
       print(f"Error: {e}")
   ```

3. **Rate Limiting**: Be mindful of API rate limits. Implement backoff strategies for production use.

4. **Token Management**: Monitor token usage to manage costs effectively.

5. **System Messages**: Use system messages to set the behavior and context for the assistant.

6. **Conversation History**: For multi-turn conversations, maintain the full message history.

## Troubleshooting

### Common Issues

**1. Authentication Error**
```
Error: Invalid API key or endpoint
```
**Solution**: Verify your `AZURE_AI_ENDPOINT` and `AZURE_AI_API_KEY` are correctly set.

**2. Model Not Found**
```
Error: Model not found
```
**Solution**: Ensure the Claude model is deployed in your Azure AI Foundry project and the model name is correct.

**3. Import Error**
```
ModuleNotFoundError: No module named 'azure.ai.inference'
```
**Solution**: Install dependencies: `pip install -r requirements.txt`

**4. Rate Limiting**
```
Error: Too many requests
```
**Solution**: Implement exponential backoff or reduce request frequency.

## Cost Considerations

- Claude models are billed based on token usage (input + output tokens)
- Check Azure AI Foundry pricing for current rates
- Use `max_tokens` to control costs
- Monitor usage through Azure portal

## Additional Resources

- [Azure AI Foundry Documentation](https://learn.microsoft.com/azure/ai-studio/)
- [Azure AI Inference SDK](https://learn.microsoft.com/python/api/overview/azure/ai-inference-readme)
- [Anthropic Claude Documentation](https://docs.anthropic.com/)
- [Azure AI Model Router](https://learn.microsoft.com/azure/ai-studio/how-to/create-manage-compute)

## Support

For issues specific to:
- **This sample**: Open an issue in this repository
- **Azure AI Foundry**: Contact Azure support or check [Azure AI Foundry documentation](https://learn.microsoft.com/azure/ai-studio/)
- **Claude models**: Refer to [Anthropic documentation](https://docs.anthropic.com/)

## License

This project is provided as-is for educational and demonstration purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Note**: This sample demonstrates integration with Azure AI Foundry's Model Router. Ensure you have appropriate permissions and quotas configured in your Azure subscription.
