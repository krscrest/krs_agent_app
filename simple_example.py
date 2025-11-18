#!/usr/bin/env python3
"""
Simple Usage Example for Azure Anthropic Sonnet API

This is a minimal example showing how to use the Azure Anthropic Sonnet client.
Perfect for quick testing and getting started.
"""

import os
import sys

# Import the client
from azure_anthropic_sonnet_sample import AzureAnthropicSonnetClient


def main():
    """Simple example of using the Azure Anthropic Sonnet client"""
    
    print("=" * 70)
    print("Azure AI Foundry - Anthropic Claude Sonnet Simple Example")
    print("=" * 70)
    
    # Check if environment variables are set
    if not os.getenv("AZURE_AI_ENDPOINT") or not os.getenv("AZURE_AI_API_KEY"):
        print("\n❌ ERROR: Required environment variables not set!\n")
        print("Please set the following environment variables:")
        print("  export AZURE_AI_ENDPOINT='https://your-resource.inference.ml.azure.com'")
        print("  export AZURE_AI_API_KEY='your-api-key-here'\n")
        sys.exit(1)
    
    try:
        # Initialize the client
        print("\n✓ Initializing Azure Anthropic Sonnet client...")
        client = AzureAnthropicSonnetClient()
        print("✓ Client initialized successfully!\n")
        
        # Example 1: Simple question
        print("-" * 70)
        print("Example 1: Simple Question\n")
        
        messages = [
            {"role": "user", "content": "What is Azure AI Foundry? Answer in one sentence."}
        ]
        
        print(f"User: {messages[0]['content']}\n")
        print("Assistant: ", end="", flush=True)
        
        response = client.chat(messages, temperature=0.7, max_tokens=100)
        print(f"{response}\n")
        
        # Example 2: With system prompt
        print("-" * 70)
        print("Example 2: With System Prompt\n")
        
        messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant that explains concepts clearly and concisely."
            },
            {
                "role": "user",
                "content": "What is the Azure AI Model Router?"
            }
        ]
        
        print(f"System: {messages[0]['content']}")
        print(f"User: {messages[1]['content']}\n")
        print("Assistant: ", end="", flush=True)
        
        response = client.chat(messages, temperature=0.6, max_tokens=150)
        print(f"{response}\n")
        
        # Example 3: Streaming
        print("-" * 70)
        print("Example 3: Streaming Response\n")
        
        messages = [
            {
                "role": "user",
                "content": "Count from 1 to 5 and say 'done'."
            }
        ]
        
        print(f"User: {messages[0]['content']}\n")
        print("Assistant: ", end="", flush=True)
        
        for chunk in client.chat_stream(messages, temperature=0.5, max_tokens=50):
            print(chunk, end="", flush=True)
        
        print("\n")
        
        # Success message
        print("-" * 70)
        print("\n✅ All examples completed successfully!")
        print("\nNext steps:")
        print("  - See azure_anthropic_sonnet_sample.py for more advanced examples")
        print("  - Read QUICKSTART.md for more usage patterns")
        print("  - Check AZURE_ANTHROPIC_GUIDE.md for complete documentation\n")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}\n")
        print("Troubleshooting:")
        print("  1. Verify your Azure AI Foundry endpoint and API key")
        print("  2. Ensure Claude model is deployed in Azure AI Foundry")
        print("  3. Check your network connection")
        print("  4. Review AZURE_ANTHROPIC_GUIDE.md for detailed setup instructions\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
