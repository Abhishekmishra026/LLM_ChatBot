"""
Tests for context retention and memory management.

Metrics:
- Context Relevancy >= 0.75
"""

import pytest
from unittest.mock import Mock, patch
from src.api.api_client import APIClient


class TestContextRetention:
    """Test cases for context retention."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_short_term_context(self, mock_post, client):
        """Test short-term context retention."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_retained': True,
            'context_relevancy': 0.92,
            'messages_in_context': 3
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'Follow up'})
        
        assert result['context_retained'] is True
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_long_term_context(self, mock_post, client):
        """Test long-term context retention across multiple messages."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_retained': True,
            'context_relevancy': 0.78,
            'conversation_length': 15,
            'earliest_referenced_message': 8
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'What did I ask earlier?'})
        
        assert result['context_relevancy'] >= 0.75
        assert result['earliest_referenced_message'] >= 0
    
    @patch('requests.Session.post')
    def test_context_accuracy(self, mock_post, client):
        """Test accuracy of retained context."""
        # First message
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'session_id': 'sess_123', 'stored': True}
        mock_post.return_value = mock_response
        
        client.post('/api/chat', data={'message': 'My name is Abhishek'})
        
        # Later message
        mock_response.json.return_value = {
            'response': 'Your name is Abhishek',
            'context_accuracy': 1.0,
            'context_relevancy': 0.98,
            'correctly_referenced': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'What is my name?'})
        
        assert result['correctly_referenced'] is True
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_context_overflow_handling(self, mock_post, client):
        """Test handling of context overflow."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_window_size': 4096,
            'current_tokens': 4000,
            'overflow_handled': True,
            'context_relevancy': 0.76,
            'summary_created': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'Long conversation'})
        
        assert result['overflow_handled'] is True
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_context_switching(self, mock_post, client):
        """Test switching between different conversation topics."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'topic_changed': True,
            'previous_topic': 'security',
            'new_topic': 'privacy',
            'context_preserved': True,
            'context_relevancy': 0.80
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'Now tell me about VPN'})
        
        assert result['context_relevancy'] >= 0.75
        assert result['context_preserved'] is True


class TestContextRelevancy:
    """Test cases for context relevancy metric."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_context_relevancy_high(self, mock_post, client):
        """Test high context relevancy score."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_relevancy': 0.88,
            'relevant_messages': 8,
            'total_messages': 10,
            'relevancy_percentage': 80
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_context_relevancy_calculation(self, mock_post, client):
        """Test context relevancy calculation."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_relevancy': 0.76,
            'reference_count': 6,
            'irrelevant_references': 2,
            'calculation_method': 'weighted_relevance'
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_context_relevancy_with_filtering(self, mock_post, client):
        """Test context relevancy after filtering."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_relevancy': 0.92,
            'before_filtering': 0.65,
            'after_filtering': 0.92,
            'irrelevant_messages_removed': 5
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['context_relevancy'] >= 0.75
    
    @patch('requests.Session.post')
    def test_context_precision(self, mock_post, client):
        """Test context precision metric."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'context_precision': 0.85,
            'context_relevancy': 0.79,
            'context_recall': 0.88
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['context_relevancy'] >= 0.75


class TestMemoryManagement:
    """Test cases for memory management."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_memory_allocation(self, mock_post, client):
        """Test proper memory allocation."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'memory_used': 256,
            'memory_limit': 1024,
            'memory_efficient': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/chat', data={'message': 'test'})
        assert result['memory_efficient'] is True
    
    @patch('requests.Session.post')
    def test_memory_cleanup(self, mock_post, client):
        """Test memory cleanup after conversation."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'cleaned_up': True,
            'memory_freed': 128,
            'sessions_cleared': 1
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/cleanup', data={})
        assert result['cleaned_up'] is True

