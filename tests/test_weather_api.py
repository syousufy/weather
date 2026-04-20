import pytest
import json
import os
import logging
from utils.api_client import APIClient
from utils.config import Config
from utils.helpers import Helpers
from utils.excel_writer import ExcelWriter

logger = logging.getLogger(__name__)

@pytest.fixture(scope="module")
def api_client():
    """
    Fixture to initialize and provide the API Client.
    """
    return APIClient(base_url=Config.BASE_URL, headers=Config.HEADERS)

@pytest.fixture(scope="module")
def test_data():
    """
    Fixture to load test data from JSON.
    """
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'test_data.json')
    with open(data_path, 'r') as f:
        return json.load(f)

def test_fetch_and_export_weather_conditions(api_client, test_data):
    """
    Test case to fetch weather conditions from XML API, parse it, and export to Excel.
    """
    endpoint = test_data['weather_api']['endpoint']
    
    logger.info(f"Starting test: fetch and export weather conditions from {endpoint}")
    
    # 1. API Call
    response = api_client.get(endpoint)
    
    # 2. Assertions
    assert response.status_code == 200, f"Expected 200 OK, got {response.status_code}"
    assert "xml" in response.headers.get("Content-Type", ""), "Expected XML content type"
    
    # 3. Parse XML
    xml_data = response.text
    parsed_dict = Helpers.parse_xml_to_dict(xml_data)
    
    assert parsed_dict is not None, "Failed to parse XML response"
    
    # Extract the condition list (dynamically adjusting to the API structure)
    try:
        conditions = Helpers.extract_weather_conditions(parsed_dict)
    except ValueError as e:
        pytest.fail(f"Could not extract conditions: {e}")
        
    assert isinstance(conditions, list) and len(conditions) > 0, "No weather conditions extracted"
    
    # 4. Store extracted data into an Excel file
    excel_file_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'weather_conditions.xlsx')
    
    ExcelWriter.write_to_excel(conditions, excel_file_path, sheet_name="Conditions")
    
    # Verify Excel file was created
    assert os.path.exists(excel_file_path), "Excel file was not created"
    
    logger.info("Test completed successfully.")
