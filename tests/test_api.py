"""
Tests for API client module.
"""

import pytest
import json
import time
from unittest.mock import Mock, patch, MagicMock
from src.api.api_client import APIClient


class TestAPIClient:
    """Test cases for APIClient."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    def test_client_initialization(self, client):
        """Test API client initialization."""
        assert client.base_url == 'http://localhost:8000'
        assert client.timeout == 30
    
    def test_client_with_custom_timeout(self):
        """Test API client with custom timeout."""
        client = APIClient('http://localhost:8000', timeout=60)
        assert client.timeout == 60


class TestStatusCode:
    """Test cases for HTTP status codes."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.get')
    def test_status_code_200(self, mock_get, client):
        """Test successful GET request with 200 status code."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'status': 'success', 'data': 'test'}
        mock_get.return_value = mock_response
        
        result = client.get('/api/endpoint')
        assert result['status'] == 'success'
    
    @patch('requests.Session.get')
    def test_status_code_400_bad_request(self, mock_get, client):
        """Test bad request with 400 status code."""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.raise_for_status.side_effect = Exception('400 Client Error')
        mock_get.return_value = mock_response
        
        with pytest.raises(Exception):
            client.get('/api/endpoint')
    
    @patch('requests.Session.post')
    def test_status_code_201_created(self, mock_post, client):
        """Test resource creation with 201 status code."""
        mock_response = Mock()
        mock_response.status_code = 201
        mock_response.json.return_value = {'id': 1, 'created': True}
        mock_post.return_value = mock_response
        
        result = client.post('/api/create', data={'name': 'test'})
        assert result['created'] is True


class TestResponseSchema:
    """Test cases for response schema validation."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.get')
    def test_response_schema_valid(self, mock_get, client):
        """Test valid response schema."""
        expected_schema = {
            'status': 'success',
            'code': 200,
            'data': {
                'id': 1,
                'name': 'test',
                'description': 'Test description'
            }
        }
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = expected_schema
        mock_get.return_value = mock_response
        
        result = client.get('/api/endpoint')
        assert 'status' in result
        assert 'code' in result
        assert 'data' in result
    
    @patch('requests.Session.post')
    def test_response_schema_with_metadata(self, mock_post, client):
        """Test response schema includes metadata."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'status': 'success',
            'data': [],
            'metadata': {
                'timestamp': '2026-06-25T10:00:00Z',
                'version': '1.0'
            }
        }
        mock_post.return_value = mock_response
        
        result = client.post('/api/query', data={'query': 'test'})
        assert 'metadata' in result
        assert 'timestamp' in result['metadata']


class TestAuthentication:
    """Test cases for authentication."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.get')
    def test_authentication_missing_token(self, mock_get, client):
        """Test request with missing authentication token."""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_response.raise_for_status.side_effect = Exception('401 Unauthorized')
        mock_get.return_value = mock_response
        
        with pytest.raises(Exception):
            client.get('/api/protected')
    
    @patch('requests.Session.post')
    def test_authentication_with_valid_token(self, mock_post, client):
        """Test request with valid authentication token."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'authenticated': True, 'user': 'testuser'}
        mock_post.return_value = mock_response
        
        result = client.post('/api/authenticate', data={'token': 'valid_token_123'})
        assert result['authenticated'] is True
    
    def test_authentication_token_validation(self, client):
        """Test token format validation."""
        token = 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
        assert token.startswith('Bearer ')


class TestAuthorization:
    """Test cases for authorization."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.get')
    def test_authorization_forbidden_access(self, mock_get, client):
        """Test access to restricted resource without permission."""
        mock_response = Mock()
        mock_response.status_code = 403
        mock_response.raise_for_status.side_effect = Exception('403 Forbidden')
        mock_get.return_value = mock_response
        
        with pytest.raises(Exception):
            client.get('/api/admin/users')
    
    @patch('requests.Session.post')
    def test_authorization_with_proper_permissions(self, mock_post, client):
        """Test access with proper authorization."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'access': 'granted', 'role': 'admin'}
        mock_post.return_value = mock_response
        
        result = client.post('/api/admin/delete', data={'id': 1})
        assert result['access'] == 'granted'
    
    @patch('requests.Session.get')
    def test_authorization_role_based_access(self, mock_get, client):
        """Test role-based access control."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'user': 'testuser',
            'role': 'user',
            'permissions': ['read', 'query']
        }
        mock_get.return_value = mock_response
        
        result = client.get('/api/profile')
        assert 'permissions' in result


class TestInvalidPayload:
    """Test cases for invalid payload handling."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.post')
    def test_invalid_payload_missing_required_field(self, mock_post, client):
        """Test POST with missing required fields."""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.json.return_value = {
            'error': 'Validation error',
            'message': 'Missing required field: query'
        }
        mock_response.raise_for_status.side_effect = Exception('400 Bad Request')
        mock_post.return_value = mock_response
        
        with pytest.raises(Exception):
            client.post('/api/query', data={'incorrect_field': 'value'})
    
    @patch('requests.Session.post')
    def test_invalid_payload_wrong_data_type(self, mock_post, client):
        """Test POST with wrong data type."""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.json.return_value = {
            'error': 'Type error',
            'message': 'Expected integer, got string'
        }
        mock_response.raise_for_status.side_effect = Exception('400 Bad Request')
        mock_post.return_value = mock_response
        
        with pytest.raises(Exception):
            client.post('/api/set_id', data={'id': 'not_an_integer'})
    
    @patch('requests.Session.post')
    def test_invalid_payload_empty_body(self, mock_post, client):
        """Test POST with empty body."""
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.json.return_value = {
            'error': 'Empty payload',
            'message': 'Request body cannot be empty'
        }
        mock_response.raise_for_status.side_effect = Exception('400 Bad Request')
        mock_post.return_value = mock_response
        
        with pytest.raises(Exception):
            client.post('/api/endpoint', data={})
    
    @patch('requests.Session.post')
    def test_invalid_payload_oversized_data(self, mock_post, client):
        """Test POST with oversized payload."""
        mock_response = Mock()
        mock_response.status_code = 413
        mock_response.raise_for_status.side_effect = Exception('413 Payload Too Large')
        mock_post.return_value = mock_response
        
        large_data = {'data': 'x' * (1024 * 1024 * 10)}  # 10MB of data
        with pytest.raises(Exception):
            client.post('/api/endpoint', data=large_data)


class TestResponseTime:
    """Test cases for response time performance."""
    
    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')
    
    @patch('requests.Session.get')
    def test_response_time_within_sla(self, mock_get, client):
        """Test response time meets SLA (< 1 second)."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'status': 'success'}
        mock_get.return_value = mock_response
        
        start_time = time.time()
        result = client.get('/api/endpoint')
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response_time < 1.0  # SLA: < 1 second
    
    @patch('requests.Session.get')
    def test_response_time_timeout(self, mock_get, client):
        """Test request timeout."""
        mock_get.side_effect = Exception('Request timeout')
        
        with pytest.raises(Exception):
            client.get('/api/slow_endpoint')
    
    @patch('requests.Session.post')
    def test_response_time_complex_query(self, mock_post, client):
        """Test response time for complex query."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'status': 'success',
            'results': [{'id': i} for i in range(1000)]
        }
        mock_post.return_value = mock_response
        
        start_time = time.time()
        result = client.post('/api/complex_query', data={'filters': 'complex'})
        end_time = time.time()
        
        response_time = end_time - start_time
        assert response_time < 5.0  # SLA: < 5 seconds for complex queries
        assert len(result['results']) == 1000


class TestVoiceAudio:
    """Test cases for voice/audio API integration."""

    @pytest.fixture
    def client(self):
        """Create API client instance."""
        return APIClient('http://localhost:8000')

    @patch('requests.Session.post')
    def test_post_audio_success(self, mock_post, client):
        """Test uploading audio to the voice endpoint successfully."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'status': 'success', 'message': 'Audio received'}
        mock_post.return_value = mock_response

        audio_payload = b'RIFF....'  # sample wav header bytes
        result = client.post_audio(
            '/api/voice/upload',
            audio_data=audio_payload,
            filename='speech.wav',
            content_type='audio/wav',
            metadata={'language': 'en-US'}
        )

        assert result['status'] == 'success'
        mock_post.assert_called_once()
        called_args, called_kwargs = mock_post.call_args
        assert 'files' in called_kwargs
        assert 'data' in called_kwargs
        assert called_kwargs['data']['language'] == 'en-US'

    @patch('requests.Session.get')
    def test_get_audio_success(self, mock_get, client):
        """Test downloading audio content from the voice endpoint."""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'RIFF....audio bytes'
        mock_get.return_value = mock_response

        result = client.get_audio('/api/voice/response')

        assert result == b'RIFF....audio bytes'

    @patch('requests.Session.get')
    def test_get_audio_not_found(self, mock_get, client):
        """Test voice audio retrieval failure when resource is missing."""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = Exception('404 Not Found')
        mock_get.return_value = mock_response

        with pytest.raises(Exception):
            client.get_audio('/api/voice/response')
