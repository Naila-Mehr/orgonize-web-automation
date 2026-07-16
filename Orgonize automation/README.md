# Orgonize QA Automation Framework

Modern Playwright Async Python + Pytest automation framework for the Orgonize event management platform.

## Features

✅ **Simple & Clean**: Minimal abstraction, easy for junior QA engineers  
✅ **Fast**: Async/await for parallel execution  
✅ **Production Ready**: Professional reporting and failure handling  
✅ **Easy to Maintain**: Clear structure and naming conventions  
✅ **Comprehensive**: Smoke and regression tests with edge cases  

## Technology Stack

- **Python 3.13+**
- **Playwright Async** - Modern browser automation
- **Pytest** - Test framework with async support
- **Allure** - Advanced reporting

## Project Structure

```
project/
├── pages/                 # Page Object Models
│   ├── base_page.py      # Base class with common methods
│   ├── login_page.py     # Login/signup flows
│   ├── dashboard_page.py # Organizer dashboard
│   ├── events_page.py    # Event creation & management
│   ├── organizer_page.py # Business profile creation
│   └── competition_page.py
│
├── tests/                # Test files
│   ├── smoke/           # Critical path tests
│   │   └── test_smoke_flows.py
│   └── regression/      # Comprehensive tests
│       └── test_regression.py
│
├── fixtures/            # Pytest fixtures
│   └── browser_fixture.py
│
├── utils/               # Utilities
│   ├── config.py        # Configuration management
│   └── logger.py        # Logging setup
│
├── conftest.py         # Pytest main configuration
├── pytest.ini          # Pytest settings
└── requirements.txt    # Python dependencies
```

## Installation

### 1. Clone Repository
```bash
git clone <repository-url>
cd orgonize-automation
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers
```bash
playwright install chromium
playwright install firefox
playwright install webkit
```

### 5. Create .env File
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Configuration

Create `.env` file:

```env
BASE_URL=http://localhost:3000
BROWSER=chromium
HEADLESS=true
SLOWMO=0
TIMEOUT=30000
TEST_EMAIL=test@example.com
TEST_PASSWORD=Password123!
TEST_PHONE=0891234567
```

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Only Smoke Tests
```bash
pytest -m smoke
```

### Run Only Regression Tests
```bash
pytest -m regression
```

### Run Tests with Detailed Output
```bash
pytest -v
```

### Run Tests in Headed Mode (see browser)
```bash
HEADLESS=false pytest -v
```

### Run Tests with Video Recording
```bash
pytest -v
# Videos saved in: videos/
```

### Run Tests with Trace Recording
```bash
pytest -v
# Traces saved in: traces/
```

### Run Specific Test File
```bash
pytest tests/smoke/test_smoke_flows.py
```

### Run Specific Test Class
```bash
pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke
```

### Run Specific Test
```bash
pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke::test_login_page_displays
```

## Allure Reporting

### Generate Allure Report
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

### View Report
```bash
# Report opens in browser automatically with:
allure serve allure-results
```

## Page Object Examples

### Login Page
```python
async def test_user_login(login_page):
    await login_page.navigate()
    await login_page.login_with_phone()
    assert await login_page.verify_modal_visible()
```

### Dashboard Page
```python
async def test_dashboard_access(dashboard_page):
    await dashboard_page.navigate_to_dashboard()
    assert await dashboard_page.is_dashboard_visible()
    
    revenue = await dashboard_page.get_current_revenue()
    followers = await dashboard_page.get_followers_count()
```

### Event Creation
```python
async def test_create_event(events_page):
    event_data = {
        "title": "Music Festival",
        "type": "public",
        "venue": "Central Park",
        "address": "123 Main St",
        "start_date": "15/03/2025",
        "start_time": "18:00",
        "end_date": "15/03/2025",
        "end_time": "23:00",
    }
    await events_page.navigate_to_events()
    await events_page.create_basic_event(event_data)
```

## Page Object Features

Each page object contains:

### Locators
```python
self.email_input = page.get_by_test_id("email")
self.password_input = page.get_by_test_id("password")
self.login_btn = page.get_by_role("button", name="Login")
```

### Test Data
```python
self.valid_email = TEST_DATA["valid_email"]
self.valid_password = TEST_DATA["valid_password"]
```

### Reusable Actions
```python
async def login(self):
    await self.email_input.fill(self.valid_email)
    await self.password_input.fill(self.valid_password)
    await self.login_btn.click()
```

### Assertions
```python
async def verify_dashboard_visible(self) -> bool:
    return await self.is_visible(self.dashboard_title)
```

### Business Logic
```python
async def login_and_create_event(self, event_data):
    await self.login()
    await self.navigate_to_events()
    # ... create event
```

## Locator Priority

1. `get_by_test_id()` - Best practice
2. `get_by_role()` - Accessible
3. `get_by_label()` - Form labels
4. `get_by_text()` - Text content
5. CSS Selector - Last resort

## Writing New Tests

### 1. Create Test File
```python
import pytest
from pages.login_page import LoginPage

class TestNewFeature:
    @pytest.mark.smoke
    async def test_feature_works(self, login_page: LoginPage):
        await login_page.navigate()
        # Test implementation
        assert True
```

### 2. Use Page Fixtures
Fixtures are automatically available:
- `login_page`
- `dashboard_page`
- `events_page`
- `organizer_page`
- `competition_page`

### 3. Follow Naming Convention
```python
# Tests
test_<feature>_<scenario>.py

# Methods
async def <action>_<element>()
async def verify_<assertion>()
async def is_<state>()
```

### 4. Keep Tests Simple
```python
@pytest.mark.smoke
async def test_user_can_login(login_page):
    await login_page.navigate()
    await login_page.login_with_phone()
    # One assertion per test ideally
    assert True
```

## Debugging

### Take Screenshots
```python
async def test_something(login_page):
    await login_page.navigate()
    await login_page.take_screenshot("step1_home_page")
```

### Enable Slow Motion
```bash
SLOWMO=1000 pytest -v  # 1 second delay
```

### View Playwright Inspector
```bash
PWDEBUG=1 pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke::test_login_page_displays -s
```

### Enable Debug Logging
```bash
# Check logs in logs/test_execution.log
```

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Run Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.13'
      - run: pip install -r requirements.txt
      - run: playwright install
      - run: pytest -m smoke --alluredir=allure-results
      - name: Publish Allure Report
        uses: simple-elf/allure-report-action@master
```

## Best Practices

✅ Keep tests focused and independent  
✅ Use descriptive test names  
✅ One assertion per test when possible  
✅ Use page objects for all interactions  
✅ Follow async/await pattern  
✅ Log important steps  
✅ Take screenshots on failures  
✅ Use fixtures for setup/teardown  
✅ Mark tests appropriately (@pytest.mark.smoke, @pytest.mark.regression)  

## Troubleshooting

### Tests timing out
```bash
# Increase timeout in .env
TIMEOUT=60000  # 60 seconds
```

### Browser won't launch
```bash
# Reinstall Playwright browsers
playwright install chromium --with-deps
```

### Tests failing on CI
```bash
# Use headless mode
HEADLESS=true pytest -v

# Check for timing issues
SLOWMO=500 pytest -v
```

## Contributing

1. Create a new branch for your feature
2. Write tests following the framework conventions
3. Ensure all tests pass: `pytest -v`
4. Submit a pull request

## Support

For issues and questions:
1. Check logs: `logs/test_execution.log`
2. Review Allure reports
3. Check Playwright documentation: https://playwright.dev/python/

## License

Proprietary - Orgonize QA Automation Framework
