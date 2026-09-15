"""
Configuration management for the test framework.
"""

import os
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).parent.parent
# test data path
TEST_DATA_DIR = BASE_DIR / "test_data"
EVENT_DATA_PATH = TEST_DATA_DIR / "event_data.json"
COMPETITION_DATA_PATH = TEST_DATA_DIR / "competition_data.json"
EVENT_COMPETITION_DATA_PATH = TEST_DATA_DIR / "event_competition_data.json"


# URLs
BASE_URL = os.getenv("BASE_URL", "https://staging.orgonize.com/")
API_URL = os.getenv("API_URL", "https://staging-api.orgonize.com/Competition")

# Playwright Configuration
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
SLOWMO = int(os.getenv("SLOWMO", 30000))
TIMEOUT = int(os.getenv("TIMEOUT",30000 ))  # 30 seconds

# Browser Configuration
BROWSER = os.getenv("BROWSER", "chromium")  # chromium, firefox, webkit
ARGS = [
    "--disable-blink-features=AutomationControlled",
    "--disable-web-resources",
]

# Test Data
TEST_DATA = {
    # "valid_email": os.getenv("TEST_EMAIL", "test@example.com"),
    "valid_OTP": os.getenv("TEST_OTP", "123456"),
    # "country_code": "+92",
    "phone": os.getenv("TEST_PHONE", "3145391827"),
}

# Reporting
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
VIDEOS_DIR = BASE_DIR / "videos"
TRACES_DIR = BASE_DIR / "traces"

# Create directories if they don't exist
SCREENSHOTS_DIR.mkdir(exist_ok=True)
VIDEOS_DIR.mkdir(exist_ok=True)
TRACES_DIR.mkdir(exist_ok=True)

# Allure Configuration
ALLURE_DIR = BASE_DIR / "allure-results"
ALLURE_DIR.mkdir(exist_ok=True)
