from config.settings import BASE_URL, API_KEY

class Config:
    """
    Wrapper for configuration access across the framework.
    """
    BASE_URL = BASE_URL
    API_KEY = API_KEY
    
    # Common headers
    HEADERS = {
        "Accept": "*/*",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
