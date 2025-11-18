"""
Azure AI Foundry - Anthropic Claude Sonnet API Sample
======================================================

This sample demonstrates how to use the Anthropic Claude Sonnet model
through Azure AI Foundry using the Azure AI Model router.

Prerequisites:
- Azure subscription with Azure AI Foundry access
- Anthropic Claude model deployed in Azure AI Foundry
- Required Python packages installed (see requirements.txt)
"""

import os
from typing import List, Dict, Optional
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import (
    SystemMessage,
    UserMessage,
    AssistantMessage,
)
from azure.core.credentials import AzureKeyCredential


class AzureAnthropicSonnetClient:
    """
    Client for interacting with Anthropic Claude Sonnet via Azure AI Foundry Model Router.
    
    This class provides a simplified interface to the Azure AI Model Router
    for accessing Anthropic's Claude Sonnet models.
    """
    
    def __init__(
        self,
        endpoint: Optional[str] = None,
        api_key: Optional[str] = None,
        model_name: str = "claude-3-5-sonnet-20241022"
    ):
        """
        Initialize the Azure Anthropic Sonnet client.
        
        Args:
            endpoint: Azure AI Foundry endpoint URL. If not provided, will use AZURE_AI_ENDPOINT env var.
            api_key: Azure AI Foundry API key. If not provided, will use AZURE_AI_API_KEY env var.
            model_name: The Anthropic model to use (default: claude-3-5-sonnet-20241022)
        
        Raises:
            ValueError: If endpoint or API key is not provided and not found in environment
        """
        self.endpoint = endpoint or os.getenv("AZURE_AI_ENDPOINT")
        self.api_key = api_key or os.getenv("AZURE_AI_API_KEY")
        self.model_name = model_name
        
        if not self.endpoint:
            raise ValueError(
                "Azure AI endpoint must be provided or set in AZURE_AI_ENDPOINT environment variable"
            )
        
        if not self.api_key:
            raise ValueError(
                "Azure AI API key must be provided or set in AZURE_AI_API_KEY environment variable"
            )
        
        # Initialize the ChatCompletionsClient with Azure credentials
        self.client = ChatCompletionsClient(
            endpoint=self.endpoint,
            credential=AzureKeyCredential(self.api_key)
        )
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        top_p: float = 1.0,
        stream: bool = False
    ) -> str:
        """
        Send a chat completion request to Claude Sonnet via Azure AI Model Router.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content' keys
            temperature: Sampling temperature (0.0 to 1.0)
            max_tokens: Maximum tokens to generate
            top_p: Nucleus sampling parameter
            stream: Whether to stream the response
        
        Returns:
            The assistant's response as a string
        
        Example:
            >>> client = AzureAnthropicSonnetClient()
            >>> messages = [
            ...     {"role": "system", "content": "You are a helpful assistant."},
            ...     {"role": "user", "content": "What is Azure AI Foundry?"}
            ... ]
            >>> response = client.chat(messages)
            >>> print(response)
        """
        # Convert message dictionaries to Azure AI message objects
        formatted_messages = self._format_messages(messages)
        
        # Make the API call
        response = self.client.complete(
            messages=formatted_messages,
            model=self.model_name,
            temperature=temperature,
            max_tokens=max_tokens,
            top_p=top_p
        )
        
        # Extract and return the response content
        if response.choices and len(response.choices) > 0:
            return response.choices[0].message.content
        
        return ""
    
    def chat_stream(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        top_p: float = 1.0
    ):
        """
        Send a streaming chat completion request to Claude Sonnet.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content' keys
            temperature: Sampling temperature (0.0 to 1.0)
            max_tokens: Maximum tokens to generate
            top_p: Nucleus sampling parameter
        
        Yields:
            Chunks of the assistant's response
        
        Example:
            >>> client = AzureAnthropicSonnetClient()
            >>> messages = [{"role": "user", "content": "Tell me a story"}]
            >>> for chunk in client.chat_stream(messages):
            ...     print(chunk, end="", flush=True)
        """
        formatted_messages = self._format_messages(messages)
        
        response = self.client.complete(
            messages=formatted_messages,
            model=self.model_name,
            temperature=temperature,
            max_tokens=max_tokens,
            top_p=top_p,
            stream=True
        )
        
        for chunk in response:
            if chunk.choices and len(chunk.choices) > 0:
                delta = chunk.choices[0].delta
                if hasattr(delta, 'content') and delta.content:
                    yield delta.content
    
    def _format_messages(self, messages: List[Dict[str, str]]):
        """
        Convert message dictionaries to Azure AI message objects.
        
        Args:
            messages: List of dictionaries with 'role' and 'content' keys
        
        Returns:
            List of Azure AI message objects
        """
        formatted = []
        for msg in messages:
            role = msg.get("role", "user").lower()
            content = msg.get("content", "")
            
            if role == "system":
                formatted.append(SystemMessage(content=content))
            elif role == "assistant":
                formatted.append(AssistantMessage(content=content))
            else:  # default to user
                formatted.append(UserMessage(content=content))
        
        return formatted


def example_simple_chat():
    """Example 1: Simple chat completion"""
    print("=" * 70)
    print("Example 1: Simple Chat Completion")
    print("=" * 70)
    
    # Initialize the client
    client = AzureAnthropicSonnetClient()
    
    # Create a simple conversation
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant specialized in Azure services."
        },
        {
            "role": "user",
            "content": "Explain what Azure AI Foundry is in 2-3 sentences."
        }
    ]
    
    # Get response
    response = client.chat(messages, temperature=0.7, max_tokens=200)
    print(f"\nUser: {messages[1]['content']}")
    print(f"\nAssistant: {response}\n")


def example_multi_turn_conversation():
    """Example 2: Multi-turn conversation"""
    print("=" * 70)
    print("Example 2: Multi-turn Conversation")
    print("=" * 70)
    
    client = AzureAnthropicSonnetClient()
    
    # Simulate a conversation history
    messages = [
        {
            "role": "system",
            "content": "You are a Python programming expert."
        },
        {
            "role": "user",
            "content": "What are the benefits of using type hints in Python?"
        },
        {
            "role": "assistant",
            "content": "Type hints in Python provide better code documentation, enable better IDE support with autocomplete and error detection, and help catch bugs early through static type checking tools."
        },
        {
            "role": "user",
            "content": "Can you show me a simple example?"
        }
    ]
    
    response = client.chat(messages, temperature=0.5, max_tokens=300)
    print(f"\nUser: {messages[-1]['content']}")
    print(f"\nAssistant: {response}\n")


def example_streaming_response():
    """Example 3: Streaming response"""
    print("=" * 70)
    print("Example 3: Streaming Response")
    print("=" * 70)
    
    client = AzureAnthropicSonnetClient()
    
    messages = [
        {
            "role": "system",
            "content": "You are a creative writing assistant."
        },
        {
            "role": "user",
            "content": "Write a haiku about cloud computing."
        }
    ]
    
    print(f"\nUser: {messages[1]['content']}")
    print("\nAssistant: ", end="", flush=True)
    
    for chunk in client.chat_stream(messages, temperature=0.8, max_tokens=100):
        print(chunk, end="", flush=True)
    
    print("\n")


def example_code_generation():
    """Example 4: Code generation with specific parameters"""
    print("=" * 70)
    print("Example 4: Code Generation")
    print("=" * 70)
    
    client = AzureAnthropicSonnetClient()
    
    messages = [
        {
            "role": "system",
            "content": "You are an expert Python developer. Provide clean, well-documented code."
        },
        {
            "role": "user",
            "content": "Write a Python function that calculates the Fibonacci sequence up to n terms using memoization."
        }
    ]
    
    # Use lower temperature for more deterministic code generation
    response = client.chat(messages, temperature=0.3, max_tokens=500)
    print(f"\nUser: {messages[1]['content']}")
    print(f"\nAssistant:\n{response}\n")


def example_with_custom_model():
    """Example 5: Using a different Claude model"""
    print("=" * 70)
    print("Example 5: Custom Model Selection")
    print("=" * 70)
    
    # You can specify different Claude models available in Azure
    # Examples: claude-3-5-sonnet-20241022, claude-3-opus-20240229, etc.
    client = AzureAnthropicSonnetClient(
        model_name="claude-3-5-sonnet-20241022"
    )
    
    messages = [
        {
            "role": "user",
            "content": "What model are you, and what are your capabilities?"
        }
    ]
    
    response = client.chat(messages, max_tokens=300)
    print(f"\nUser: {messages[0]['content']}")
    print(f"\nAssistant: {response}\n")


def main():
    """
    Main function to run all examples.
    
    Make sure to set the following environment variables before running:
    - AZURE_AI_ENDPOINT: Your Azure AI Foundry endpoint URL
    - AZURE_AI_API_KEY: Your Azure AI Foundry API key
    """
    
    try:
        # Check if environment variables are set
        if not os.getenv("AZURE_AI_ENDPOINT") or not os.getenv("AZURE_AI_API_KEY"):
            print("ERROR: Required environment variables not set!")
            print("\nPlease set the following environment variables:")
            print("  - AZURE_AI_ENDPOINT: Your Azure AI Foundry endpoint URL")
            print("  - AZURE_AI_API_KEY: Your Azure AI Foundry API key")
            print("\nExample:")
            print('  export AZURE_AI_ENDPOINT="https://your-resource.openai.azure.com/"')
            print('  export AZURE_AI_API_KEY="your-api-key-here"')
            return
        
        print("\n" + "=" * 70)
        print("Azure AI Foundry - Anthropic Claude Sonnet Examples")
        print("=" * 70 + "\n")
        
        # Run all examples
        example_simple_chat()
        example_multi_turn_conversation()
        example_streaming_response()
        example_code_generation()
        example_with_custom_model()
        
        print("=" * 70)
        print("All examples completed successfully!")
        print("=" * 70)
        
    except Exception as e:
        print(f"\nERROR: {str(e)}")
        print("\nPlease ensure:")
        print("1. Your Azure AI Foundry endpoint and API key are correct")
        print("2. The Anthropic Claude model is deployed in your Azure AI Foundry")
        print("3. You have the necessary permissions to access the model")


if __name__ == "__main__":
    main()
