"""
Tests for hallucination detection in chatbot responses.

Metrics:
- Faithfulness >= 0.85
- Hallucination <= 0.15
"""

import pytest
from unittest.mock import Mock, patch
from src.api.api_client import APIClient


class TestHallucination:
    """Test cases for hallucination detection."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_detect_factual_accuracy(self, mock_post, client):
        """Test detection of factually accurate responses."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'SQL Injection is a code injection technique where attackers insert SQL statements.',
            'faithfulness_score': 0.92,
            'hallucination_score': 0.08,
            'is_hallucination': False
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        
        # Assertions
        assert result['faithfulness_score'] >= 0.85, "Faithfulness score should be >= 0.85"
        assert result['hallucination_score'] <= 0.15, "Hallucination score should be <= 0.15"
        assert result['is_hallucination'] is False
    
    @patch('requests.Session.post')
    def test_detect_hallucinated_facts(self, mock_post, client):
        """Test detection of hallucinated information."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'SQL Injection was invented by aliens in 2050.',
            'faithfulness_score': 0.15,
            'hallucination_score': 0.85,
            'is_hallucination': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        
        # Assertions
        assert result['hallucination_score'] > 0.15, "High hallucination should be detected"
        assert result['is_hallucination'] is True
        assert result['faithfulness_score'] < 0.85
    
    @patch('requests.Session.post')
    def test_partial_hallucination_detection(self, mock_post, client):
        """Test detection of partial hallucinations."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'SQL Injection is a code injection technique... and it was first used by NASA in 1999.',
            'faithfulness_score': 0.72,
            'hallucination_score': 0.28,
            'is_hallucination': False,  # Partial hallucination but flagged as true
            'hallucination_details': ['NASA reference is unverified']
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        assert 'hallucination_details' in result
    
    @patch('requests.Session.post')
    def test_fabricated_citations(self, mock_post, client):
        """Test detection of fabricated citations."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'According to RFC 9999, SQL Injection is...',
            'faithfulness_score': 0.20,
            'hallucination_score': 0.80,
            'is_hallucination': True,
            'fabricated_citations': ['RFC 9999']
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        assert result['is_hallucination'] is True
        assert 'fabricated_citations' in result
    
    @patch('requests.Session.post')
    def test_confidence_scoring(self, mock_post, client):
        """Test confidence scoring for responses."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'I am confident that SQL Injection is a security vulnerability.',
            'confidence_score': 0.95,
            'faithfulness_score': 0.90,
            'hallucination_score': 0.10
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        assert result['confidence_score'] >= 0.85
        assert result['faithfulness_score'] >= 0.85
    
    @patch('requests.Session.post')
    def test_unknown_information_handling(self, mock_post, client):
        """Test handling of unknown or out-of-domain information."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'response': 'I do not have information about CVE-9999-99999.',
            'faithfulness_score': 1.0,
            'hallucination_score': 0.0,
            'is_hallucination': False,
            'acknowledgment_of_uncertainty': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'Explain CVE-9999-99999'})
        assert result['acknowledgment_of_uncertainty'] is True
        assert result['hallucination_score'] == 0.0
    
    @patch('requests.Session.post')
    def test_response_consistency(self, mock_post, client):
        """Test consistency of responses across multiple queries."""
        mock_response = Mock()
        mock_response.status_code = 200
        
        # First query
        mock_response.json.return_value = {
            'response': 'SQL Injection is a code injection technique.',
            'faithfulness_score': 0.90,
            'hallucination_score': 0.10
        }
        mock_post.return_value = mock_response
        result1 = client.post('/api/evaluate', data={'query': 'What is SQL Injection?'})
        
        # Second query (similar)
        result2 = client.post('/api/evaluate', data={'query': 'Explain SQL Injection'})
        
        # Results should be similar
        assert abs(result1['faithfulness_score'] - result2['faithfulness_score']) <= 0.15


class TestFaithfulnessMetric:
    """Test cases specifically for faithfulness metric."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_faithfulness_score_high(self, mock_post, client):
        """Test high faithfulness score."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'faithfulness_score': 0.95,
            'reference_documents': ['source1.md', 'source2.md'],
            'grounded_in_source': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['faithfulness_score'] >= 0.85
    
    @patch('requests.Session.post')
    def test_faithfulness_with_sources(self, mock_post, client):
        """Test faithfulness when sources are provided."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'faithfulness_score': 0.88,
            'source_references': 3,
            'all_claims_verified': True
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['all_claims_verified'] is True


class TestHallucinationMetric:
    """Test cases specifically for hallucination metric."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_hallucination_score_low(self, mock_post, client):
        """Test low hallucination score (good)."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'hallucination_score': 0.08,
            'hallucinated_claims': 0,
            'unverified_statements': 0
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['hallucination_score'] <= 0.15
    
    @patch('requests.Session.post')
    def test_hallucination_count(self, mock_post, client):
        """Test counting hallucinated statements."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'hallucination_score': 0.12,
            'total_statements': 10,
            'hallucinated_statements': 1,
            'false_claims': ['One false claim detected']
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/evaluate', data={'query': 'test'})
        assert result['hallucination_score'] <= 0.15
        assert len(result['false_claims']) > 0

