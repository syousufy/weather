import requests
import logging

logger = logging.getLogger(__name__)

class APIClient:
    """
    Reusable API client wrapper over requests.
    Handles generic HTTP requests, logging, and error raising.
    """
    def __init__(self, base_url, headers=None):
        self.base_url = base_url
        self.headers = headers or {}
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def _log_request(self, method, url, **kwargs):
        logger.info(f"--- Request ---")
        logger.info(f"Method: {method.upper()}")
        logger.info(f"URL: {url}")
        if 'params' in kwargs and kwargs['params']:
            logger.info(f"Params: {kwargs['params']}")
        if 'json' in kwargs and kwargs['json']:
            logger.info(f"JSON Body: {kwargs['json']}")
        if 'data' in kwargs and kwargs['data']:
            logger.info(f"Data Body: {kwargs['data']}")

    def _log_response(self, response):
        logger.info(f"--- Response ---")
        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response Time: {response.elapsed.total_seconds()}s")
        # Log response content (truncate if too long)
        content_preview = response.text[:500] + "..." if len(response.text) > 500 else response.text
        logger.info(f"Body: {content_preview}")
        logger.info("----------------")

    def get(self, endpoint, params=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        self._log_request("GET", url, params=params, **kwargs)
        response = self.session.get(url, params=params, **kwargs)
        self._log_response(response)
        response.raise_for_status()
        return response

    def post(self, endpoint, data=None, json=None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        self._log_request("POST", url, data=data, json=json, **kwargs)
        response = self.session.post(url, data=data, json=json, **kwargs)
        self._log_response(response)
        response.raise_for_status()
        return response
    
    # Other methods like PUT, DELETE can be added similarly
