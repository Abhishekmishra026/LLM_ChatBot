"""
API Client module for interacting with the chatbot API.
"""

import requests
from typing import Dict, Any, Optional


class APIClient:
    """Client for making requests to the chatbot API."""
    
    def __init__(self, base_url: str, timeout: int = 30):
        """
        Initialize the API client.
        
        Args:
            base_url: The base URL of the API
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make a GET request to the API."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()
    
    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make a POST request to the API."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.post(url, json=data, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def post_audio(
        self,
        endpoint: str,
        audio_data: bytes,
        filename: str = 'audio.wav',
        content_type: str = 'audio/wav',
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Send an audio file to the API via multipart upload."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        files = {'file': (filename, audio_data, content_type)}
        data = metadata or {}
        response = self.session.post(url, files=files, data=data, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def get_audio(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> bytes:
        """Download audio content from the API."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(url, params=params, timeout=self.timeout, stream=True)
        response.raise_for_status()
        return response.content
    
    def close(self):
        """Close the session."""
        self.session.close()
