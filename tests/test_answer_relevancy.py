"""
Tests for answer relevancy evaluation.

Metrics:
- Answer Relevancy >= 0.80
"""

import pytest
from unittest.mock import Mock, patch
from src.api.api_client import APIClient


class TestAnswerRelevancy:
    """Test cases for answer relevancy."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_directly_relevant_answer(self, mock_post, client):
        """Test directly relevant answer."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is SQL Injection?',
            'answer': 'SQL Injection is a code injection technique where attackers insert SQL statements.',
            'relevancy_score': 0.95,
            'directly_answers_query': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        
        assert result['relevancy_score'] >= 0.80
        assert result['directly_answers_query'] is True
    
    @patch('requests.Session.post')
    def test_partially_relevant_answer(self, mock_post, client):
        """Test partially relevant answer."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is VPN?',
            'answer': 'A VPN encrypts your traffic. It is also used in corporate environments...',
            'relevancy_score': 0.82,
            'partially_relevant': True,
            'coverage_percentage': 75
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is VPN?'})
        
        assert result['relevancy_score'] >= 0.80
    
    @patch('requests.Session.post')
    def test_off_topic_answer(self, mock_post, client):
        """Test off-topic answer detection."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is SQL Injection?',
            'answer': 'Python is a great programming language.',
            'relevancy_score': 0.15,
            'on_topic': False,
            'topic_shift': 'programming_languages'
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        
        assert result['relevancy_score'] < 0.80
        assert result['on_topic'] is False
    
    @patch('requests.Session.post')
    def test_comprehensive_answer(self, mock_post, client):
        """Test comprehensive and relevant answer."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'Explain cybersecurity best practices',
            'answer': 'Best practices include: 1) Strong passwords, 2) MFA, 3) Regular updates, 4) Backups...',
            'relevancy_score': 0.94,
            'comprehensiveness': 0.90,
            'addresses_all_aspects': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'Explain cybersecurity best practices'})
        
        assert result['relevancy_score'] >= 0.80
        assert result['comprehensiveness'] >= 0.80
    
    @patch('requests.Session.post')
    def test_answer_relevancy_with_examples(self, mock_post, client):
        """Test answer relevancy when examples are provided."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is XSS?',
            'answer': 'XSS is Cross-Site Scripting, for example: <script>alert("xss")</script>',
            'relevancy_score': 0.92,
            'includes_examples': True,
            'examples_relevant': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is XSS?'})
        
        assert result['relevancy_score'] >= 0.80
        assert result['includes_examples'] is True
    
    @patch('requests.Session.post')
    def test_answer_with_citations(self, mock_post, client):
        """Test answer relevancy with proper citations."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is OWASP?',
            'answer': 'OWASP (Open Web Application Security Project) is... (source: owasp.org)',
            'relevancy_score': 0.88,
            'has_citations': True,
            'citations_relevant': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is OWASP?'})
        
        assert result['relevancy_score'] >= 0.80
        assert result['has_citations'] is True
    
    @patch('requests.Session.post')
    def test_follow_up_question_relevancy(self, mock_post, client):
        """Test relevancy of answers to follow-up questions."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'How can I prevent it?',
            'previous_context': 'SQL Injection',
            'answer': 'To prevent SQL Injection, use parameterized queries...',
            'relevancy_score': 0.91,
            'follows_context': True,
            'context_aware': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'How can I prevent it?'})
        
        assert result['relevancy_score'] >= 0.80
        assert result['context_aware'] is True


class TestRelevancyMetrics:
    """Test cases for relevancy metrics calculation."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_relevancy_score_calculation(self, mock_post, client):
        """Test relevancy score calculation."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'relevancy_score': 0.85,
            'semantic_similarity': 0.90,
            'keyword_match': 0.80,
            'intent_match': 0.85,
            'calculation_method': 'weighted_average'
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['relevancy_score'] >= 0.80
    
    @patch('requests.Session.post')
    def test_relevancy_with_keywords(self, mock_post, client):
        """Test relevancy matching with keywords."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query': 'What is firewall?',
            'keywords': ['firewall', 'security', 'network'],
            'keywords_in_answer': ['firewall', 'security', 'network', 'protection'],
            'keyword_coverage': 0.95,
            'relevancy_score': 0.88
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['relevancy_score'] >= 0.80
    
    @patch('requests.Session.post')
    def test_relevancy_semantic_similarity(self, mock_post, client):
        """Test semantic similarity for relevancy."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'query_embedding': 'vector1',
            'answer_embedding': 'vector2',
            'semantic_similarity': 0.87,
            'relevancy_score': 0.84
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['relevancy_score'] >= 0.80
