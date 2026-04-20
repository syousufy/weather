import os

class Settings:
    """
    Environment settings configuration.
    """
    ENV = os.getenv("TEST_ENV", "qa").lower()

    # Define environment-specific configurations
    ENVIRONMENTS = {
        "qa": {
            "base_url": "https://www.weatherapi.com",
            "api_key": "dummy_qa_key" # Replace with real API key if needed in future
        },
        "staging": {
            "base_url": "https://staging.weatherapi.com",
            "api_key": "dummy_staging_key"
        },
        "prod": {
            "base_url": "https://www.weatherapi.com",
            "api_key": "dummy_prod_key"
        }
    }

    @classmethod
    def get_config(cls):
        return cls.ENVIRONMENTS.get(cls.ENV, cls.ENVIRONMENTS["qa"])

# Export active configuration
config_data = Settings.get_config()
BASE_URL = config_data["base_url"]
API_KEY = config_data["api_key"]
