# API Automation Framework

This is a Python-based API automation framework using `pytest` and `requests`. It is designed to be modular, robust, and production-ready.

## Framework Structure

- **`tests/`**: Contains all test modules. Each module focuses on a specific feature or endpoint.
- **`utils/`**: Reusable components such as the API client wrapper (`api_client.py`), config loaders (`config.py`), and helper methods (`helpers.py`, `excel_writer.py`).
- **`data/`**: Stores test data such as JSON payloads or generated output files like Excel sheets.
- **`reports/`**: Auto-generated HTML reports using `pytest-html` for better visibility of test execution results.
- **`logs/`**: Captures runtime logs.
- **`config/`**: Environment-specific configurations (`settings.py`).

## Key Features

1. **API Client Wrapper**: A reusable `requests` wrapper handling generic HTTP operations, request/response logging, and generic exceptions.
2. **Environment Configuration**: Multi-environment support (QA, Staging, Prod) through `settings.py` and `config.py`.
3. **Data Export**: Ability to parse XML and export extracted data directly to Excel using `pandas` via `excel_writer.py`.
4. **Logging & Reporting**: Structured logging into `logs/execution.log` and HTML reports into `reports/pytest_html_report.html` via `pytest.ini`.

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the tests and generate a report:
   ```bash
   pytest
   ```
   *Note: pytest is configured via `pytest.ini` to automatically generate the HTML report and log files.*

## Use Case Example

The included test `test_weather_api.py` retrieves weather condition data from `https://www.weatherapi.com/docs/weather_conditions.xml`, parses the XML response, and stores the extracted data into an Excel file (`data/weather_conditions.xlsx`).
