"""
Unit tests for Azure Anthropic Sonnet Sample
Tests the code structure without requiring actual Azure credentials
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import os
import sys

# Add parent directory to path to import the sample module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from azure_anthropic_sonnet_sample import AzureAnthropicSonnetClient


class TestAzureAnthropicSonnetClient(unittest.TestCase):
    """Test cases for AzureAnthropicSonnetClient"""
    
    def setUp(self):
        """Set up test fixtures"""
        # Mock environment variables
        self.test_endpoint = "https://test.inference.ml.azure.com"
        self.test_api_key = "test-api-key-12345"
        
    def test_init_with_parameters(self):
        """Test client initialization with parameters"""
        with patch('azure_anthropic_sonnet_sample.ChatCompletionsClient'):
            client = AzureAnthropicSonnetClient(
                endpoint=self.test_endpoint,
                api_key=self.test_api_key,
                model_name="claude-3-5-sonnet-20241022"
            )
            
            self.assertEqual(client.endpoint, self.test_endpoint)
            self.assertEqual(client.api_key, self.test_api_key)
            self.assertEqual(client.model_name, "claude-3-5-sonnet-20241022")
    
    def test_init_with_env_vars(self):
        """Test client initialization with environment variables"""
        with patch.dict(os.environ, {
            'AZURE_AI_ENDPOINT': self.test_endpoint,
            'AZURE_AI_API_KEY': self.test_api_key
        }):
            with patch('azure_anthropic_sonnet_sample.ChatCompletionsClient'):
                client = AzureAnthropicSonnetClient()
                
                self.assertEqual(client.endpoint, self.test_endpoint)
                self.assertEqual(client.api_key, self.test_api_key)
    
    def test_init_missing_endpoint(self):
        """Test that ValueError is raised when endpoint is missing"""
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError) as context:
                AzureAnthropicSonnetClient(api_key=self.test_api_key)
            
            self.assertIn("endpoint", str(context.exception).lower())
    
    def test_init_missing_api_key(self):
        """Test that ValueError is raised when API key is missing"""
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError) as context:
                AzureAnthropicSonnetClient(endpoint=self.test_endpoint)
            
            self.assertIn("api key", str(context.exception).lower())
    
    def test_format_messages(self):
        """Test message formatting"""
        with patch('azure_anthropic_sonnet_sample.ChatCompletionsClient'):
            client = AzureAnthropicSonnetClient(
                endpoint=self.test_endpoint,
                api_key=self.test_api_key
            )
            
            messages = [
                {"role": "system", "content": "You are helpful."},
                {"role": "user", "content": "Hello"},
                {"role": "assistant", "content": "Hi there!"},
            ]
            
            formatted = client._format_messages(messages)
            
            # Check that we got the right number of messages
            self.assertEqual(len(formatted), 3)
    
    @patch('azure_anthropic_sonnet_sample.ChatCompletionsClient')
    def test_chat_method(self, mock_client_class):
        """Test the chat method"""
        # Create a mock response
        mock_response = Mock()
        mock_choice = Mock()
        mock_message = Mock()
        mock_message.content = "This is a test response"
        mock_choice.message = mock_message
        mock_response.choices = [mock_choice]
        
        # Set up the mock client
        mock_client_instance = Mock()
        mock_client_instance.complete.return_value = mock_response
        mock_client_class.return_value = mock_client_instance
        
        # Create client and make a request
        client = AzureAnthropicSonnetClient(
            endpoint=self.test_endpoint,
            api_key=self.test_api_key
        )
        
        messages = [{"role": "user", "content": "Hello"}]
        response = client.chat(messages, temperature=0.7, max_tokens=100)
        
        # Verify the response
        self.assertEqual(response, "This is a test response")
        
        # Verify the complete method was called
        mock_client_instance.complete.assert_called_once()
    
    @patch('azure_anthropic_sonnet_sample.ChatCompletionsClient')
    def test_chat_stream_method(self, mock_client_class):
        """Test the chat_stream method"""
        # Create mock streaming response
        mock_chunks = []
        for text in ["Hello", " world", "!"]:
            mock_chunk = Mock()
            mock_choice = Mock()
            mock_delta = Mock()
            mock_delta.content = text
            mock_choice.delta = mock_delta
            mock_chunk.choices = [mock_choice]
            mock_chunks.append(mock_chunk)
        
        # Set up the mock client
        mock_client_instance = Mock()
        mock_client_instance.complete.return_value = iter(mock_chunks)
        mock_client_class.return_value = mock_client_instance
        
        # Create client and make a streaming request
        client = AzureAnthropicSonnetClient(
            endpoint=self.test_endpoint,
            api_key=self.test_api_key
        )
        
        messages = [{"role": "user", "content": "Hello"}]
        chunks = list(client.chat_stream(messages))
        
        # Verify we got all chunks
        self.assertEqual(chunks, ["Hello", " world", "!"])
        
        # Verify the complete method was called with stream=True
        call_kwargs = mock_client_instance.complete.call_args[1]
        self.assertTrue(call_kwargs.get('stream'))


class TestModuleStructure(unittest.TestCase):
    """Test the overall module structure"""
    
    def test_imports(self):
        """Test that all necessary imports are available"""
        import azure_anthropic_sonnet_sample
        
        # Check that the main class exists
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'AzureAnthropicSonnetClient'))
        
        # Check that example functions exist
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'example_simple_chat'))
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'example_multi_turn_conversation'))
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'example_streaming_response'))
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'example_code_generation'))
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'example_with_custom_model'))
        self.assertTrue(hasattr(azure_anthropic_sonnet_sample, 'main'))


if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)
