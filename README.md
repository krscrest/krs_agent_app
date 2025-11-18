# krs_agent_app
Multi Agents Banking Assistant with Java and Semantic Kernel

## Azure AI Foundry - Anthropic Claude Sonnet Sample

This repository includes a comprehensive Python sample demonstrating how to use **Anthropic Claude Sonnet** through **Azure AI Foundry** using the **Azure AI Model Router**.

### 📚 Documentation

- **[Quick Start Guide](QUICKSTART.md)** - Get started in 5 minutes
- **[Complete Guide](AZURE_ANTHROPIC_GUIDE.md)** - Comprehensive documentation with examples
- **[Architecture Overview](ARCHITECTURE.md)** - System architecture and data flow diagrams
- **[Sample Code](azure_anthropic_sonnet_sample.py)** - Full working examples with 5 use cases
- **[Simple Example](simple_example.py)** - Minimal example to test your setup

### 🚀 Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set your Azure AI Foundry credentials:
   ```bash
   export AZURE_AI_ENDPOINT="https://your-resource.inference.ml.azure.com"
   export AZURE_AI_API_KEY="your-api-key-here"
   ```

3. Run the sample:
   ```bash
   # Run the full sample with all examples
   python azure_anthropic_sonnet_sample.py
   
   # Or run the simple example for quick testing
   python simple_example.py
   ```

### 📖 What's Included

- ✅ Complete Python client for Azure AI Foundry Model Router
- ✅ Multiple usage examples (simple chat, streaming, multi-turn conversations)
- ✅ Code generation and creative writing examples
- ✅ Best practices and configuration guidelines
- ✅ Error handling and troubleshooting tips

### 🔗 Key Files

#### Python Code
- `azure_anthropic_sonnet_sample.py` - Main sample with 5 working examples
- `simple_example.py` - Minimal example for quick testing
- `test_azure_anthropic_sample.py` - Unit tests

#### Documentation
- `AZURE_ANTHROPIC_GUIDE.md` - Complete documentation (400+ lines)
- `QUICKSTART.md` - Quick start guide
- `ARCHITECTURE.md` - Architecture diagrams and system flow
- `README.md` - This file

#### Configuration
- `requirements.txt` - Python dependencies
- `.env.example` - Environment variable template
- `.gitignore` - Git ignore rules
