# Architecture Overview

## Azure AI Foundry with Anthropic Claude Sonnet - Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     Your Python Application                      │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐   │
│  │     AzureAnthropicSonnetClient                          │   │
│  │  (azure_anthropic_sonnet_sample.py)                     │   │
│  │                                                          │   │
│  │  - Initialize with endpoint & API key                   │   │
│  │  - Format messages                                       │   │
│  │  - Handle responses                                      │   │
│  │  - Stream support                                        │   │
│  └────────────────────────────────────────────────────────┘   │
│                          │                                      │
│                          │ HTTP Requests                        │
│                          ▼                                      │
└──────────────────────────┼──────────────────────────────────────┘
                           │
                           │ Azure AI Inference SDK
                           │ (azure.ai.inference)
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                   Azure AI Foundry                               │
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐   │
│  │            Azure AI Model Router                        │   │
│  │                                                          │   │
│  │  - Routes requests to appropriate model                 │   │
│  │  - Handles authentication                                │   │
│  │  - Manages quotas and rate limits                        │   │
│  │  - Provides unified API interface                        │   │
│  └────────────────────────────────────────────────────────┘   │
│                          │                                      │
│                          │                                      │
│                          ▼                                      │
│  ┌────────────────────────────────────────────────────────┐   │
│  │         Anthropic Claude Model Deployment               │   │
│  │                                                          │   │
│  │  Model: claude-3-5-sonnet-20241022                      │   │
│  │  - Processes chat completions                            │   │
│  │  - Generates responses                                   │   │
│  │  - Supports streaming                                    │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

## Request Flow

```
1. Application Code
   ↓
   Create messages list: [{"role": "user", "content": "..."}]
   ↓
2. AzureAnthropicSonnetClient
   ↓
   Format messages → Azure AI message objects
   ↓
   Add parameters (temperature, max_tokens, etc.)
   ↓
3. Azure AI Inference SDK
   ↓
   Authenticate with AzureKeyCredential
   ↓
   Send HTTP request to Azure AI Foundry endpoint
   ↓
4. Azure AI Model Router
   ↓
   Validate authentication
   ↓
   Check quotas and rate limits
   ↓
   Route to Claude model deployment
   ↓
5. Claude Model
   ↓
   Process prompt
   ↓
   Generate response
   ↓
6. Response Path (reverse flow)
   ↓
   Claude → Router → SDK → Client → Application
```

## Component Responsibilities

### Your Application
- Define conversation context and messages
- Set model parameters (temperature, max_tokens)
- Handle responses
- Implement business logic

### AzureAnthropicSonnetClient (This Sample)
- Simplify Azure AI SDK usage
- Format messages correctly
- Handle streaming responses
- Provide clean API interface
- Manage credentials

### Azure AI Inference SDK
- Low-level HTTP communication
- Authentication handling
- Request/response serialization
- Error handling

### Azure AI Model Router
- Multi-model support
- Load balancing
- Rate limiting
- Cost tracking
- Security and compliance

### Claude Model Deployment
- Natural language understanding
- Response generation
- Context maintenance
- Token management

## Authentication Flow

```
Environment Variables or Direct Parameters
   ↓
   AZURE_AI_ENDPOINT
   AZURE_AI_API_KEY
   ↓
   ▼
AzureAnthropicSonnetClient.__init__()
   ↓
   Validate credentials
   ↓
   Create AzureKeyCredential
   ↓
   Initialize ChatCompletionsClient
   ↓
   ▼
All subsequent API calls use this authenticated client
```

## Data Flow Example

### Non-Streaming

```
messages = [{"role": "user", "content": "Hello"}]
    ↓
client.chat(messages, temperature=0.7)
    ↓
    Format messages
    ↓
    client.complete(messages, model=..., temperature=...)
    ↓
    [HTTP POST to Azure AI Foundry]
    ↓
    [Claude processes request]
    ↓
    [HTTP Response with completion]
    ↓
    Extract response.choices[0].message.content
    ↓
return "Hello! How can I help you today?"
```

### Streaming

```
client.chat_stream(messages)
    ↓
    Format messages
    ↓
    client.complete(..., stream=True)
    ↓
    [HTTP POST with stream=true]
    ↓
    [Claude generates response in chunks]
    ↓
    yield chunk 1: "Hello"
    yield chunk 2: "!"
    yield chunk 3: " How"
    yield chunk 4: " can"
    ...
    ↓
Application receives and displays chunks in real-time
```

## Key Features

### ✅ Unified Interface
- Single client for all Claude models in Azure
- Consistent API across different model versions

### ✅ Azure Integration
- Uses Azure authentication and authorization
- Integrated with Azure monitoring and logging
- Supports Azure RBAC and managed identities

### ✅ Enterprise Ready
- Built-in rate limiting
- Cost tracking through Azure
- Compliance with Azure security standards

### ✅ Flexibility
- Support for multiple Claude models
- Streaming and non-streaming modes
- Configurable parameters

## Configuration Parameters

| Parameter | Purpose | Typical Range |
|-----------|---------|---------------|
| **temperature** | Controls randomness | 0.0 (deterministic) to 1.0 (creative) |
| **max_tokens** | Limits response length | 1 to 4096+ |
| **top_p** | Nucleus sampling | 0.0 to 1.0 |
| **model_name** | Selects Claude version | e.g., claude-3-5-sonnet-20241022 |

## Security Considerations

```
┌─────────────────────────────────────────┐
│         Security Layers                  │
│                                          │
│  1. Environment Variables                │
│     - No hardcoded credentials          │
│     - Use .env or Azure Key Vault       │
│                                          │
│  2. Azure Authentication                 │
│     - AzureKeyCredential                │
│     - Supports Managed Identity         │
│     - RBAC integration                  │
│                                          │
│  3. HTTPS Transport                      │
│     - All data encrypted in transit     │
│                                          │
│  4. Azure AI Foundry                     │
│     - Rate limiting                     │
│     - Audit logging                     │
│     - Access controls                   │
│                                          │
└─────────────────────────────────────────┘
```

## Error Handling

```
Try to call API
    ↓
    ┌─────────────────────────────┐
    │ Authentication Error?        │ → Check credentials
    └─────────────────────────────┘
    ┌─────────────────────────────┐
    │ Model Not Found Error?       │ → Verify deployment
    └─────────────────────────────┘
    ┌─────────────────────────────┐
    │ Rate Limit Error?            │ → Implement backoff
    └─────────────────────────────┘
    ┌─────────────────────────────┐
    │ Token Limit Error?           │ → Reduce max_tokens
    └─────────────────────────────┘
    ┌─────────────────────────────┐
    │ Network Error?               │ → Retry with backoff
    └─────────────────────────────┘
    ↓
Success → Return response
```

## Cost Optimization

```
Your Request
    ↓
┌──────────────────────────────┐
│ Factors Affecting Cost:       │
│                               │
│ • Input tokens (prompt)       │
│ • Output tokens (response)    │
│ • Model version selected      │
│ • Request frequency           │
└──────────────────────────────┘
    ↓
Tips to Optimize:
    ↓
• Use appropriate max_tokens
• Cache common responses
• Choose right model (Haiku < Sonnet < Opus)
• Monitor usage in Azure portal
```

## Deployment Options

### Option 1: Direct Deployment
```
Azure AI Foundry → Deploy Claude → Get endpoint → Use this sample
```

### Option 2: Model as a Service (MaaS)
```
Azure AI Foundry → Model Catalog → Deploy as MaaS → Use this sample
```

### Option 3: Azure OpenAI Style
```
Azure → AI Services → Model deployments → Configure Claude → Use this sample
```

---

For more details, see:
- [AZURE_ANTHROPIC_GUIDE.md](AZURE_ANTHROPIC_GUIDE.md) - Complete documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [azure_anthropic_sonnet_sample.py](azure_anthropic_sonnet_sample.py) - Implementation
