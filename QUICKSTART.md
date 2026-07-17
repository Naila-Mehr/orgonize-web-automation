# Quick Start Guide

Get started with Orgonize QA Automation Framework in 5 minutes!

## Prerequisites

- Python 3.13+ installed
- Git
- Internet connection
- Code editor (VS Code recommended)

## Step 1: Clone/Setup Repository

```bash
# Navigate to your workspace
cd "path/to/your/workspace"

# If from git
git clone <repository-url>
cd orgonize-automation

# If starting fresh
# Files already provided
```

## Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 4: Install Playwright Browsers

```bash
playwright install chromium
# Optional: install other browsers
playwright install firefox
playwright install webkit
```

## Step 5: Configure Environment

```bash
# Copy example env
cp .env.example .env

# Edit .env with your settings (optional - defaults work fine)
# nano .env  or use your editor
```

## Step 6: Run Your First Test

```bash
# Run smoke tests
pytest -m smoke -v

# Or specific test
pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke::test_login_page_displays -v
```

## Common Commands

### Run Tests
```bash
pytest                          # All tests
pytest -m smoke                 # Smoke tests only
pytest -m regression            # Regression tests only
pytest -v                       # Verbose output
pytest -v -s                    # Show print statements
```

### Use Convenience Scripts
```bash
# Windows
run_tests.bat smoke
run_tests.bat smoke --headed
run_tests.bat all

# Linux/Mac
./run_tests.sh smoke
./run_tests.sh smoke --headed
./run_tests.sh all
```

### Generate Allure Report
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

### Debug a Test
```bash
# Run in headed mode (see browser)
pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke::test_login_page_displays -v

# With slowdown
SLOWMO=1000 pytest tests/smoke/test_smoke_flows.py -v

# With debug output
pytest tests/smoke/test_smoke_flows.py -v -s --tb=long
```

## Creating Your First Test

### 1. Create Test File
```python
# tests/smoke/test_my_feature.py

import pytest
from pages.login_page import LoginPage

class TestMyFeature:
    @pytest.mark.smoke
    async def test_something_works(self, login_page: LoginPage):
        """Test description."""
        await login_page.navigate()
        # Your test code here
        assert True
```

### 2. Run Your Test
```bash
pytest tests/smoke/test_my_feature.py -v
```

## Creating a New Page Object

### 1. Create Page File
```python
# pages/my_page.py

from playwright.async_api import Page
from pages.base_page import BasePage

class MyPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        
        # Locators
        self.title = page.get_by_test_id("title")
        self.button = page.get_by_role("button", name="Click")
    
    # Actions
    async def click_button(self) -> None:
        self.logger.info("Clicking button")
        await self.button.click()
    
    # Assertions
    async def is_visible(self) -> bool:
        return await self.is_visible(self.title)
```

### 2. Create Fixture in conftest.py
```python
@pytest.fixture
async def my_page(page):
    """My page fixture."""
    return MyPage(page)
```

### 3. Use in Tests
```python
async def test_with_my_page(my_page):
    await my_page.click_button()
    assert await my_page.is_visible()
```

## Viewing Test Results

### Screenshots on Failure
```
screenshots/
├── test_failure_1.png
└── test_failure_2.png
```

### Video Recording
```
videos/
├── test-123abc.webm
└── test-456def.webm
```

### Trace Files (Playback)
```
traces/
├── trace.zip
└── trace.har
```

### Allure Report
```bash
allure serve allure-results
# Opens in browser with:
# - Test overview
# - Failed tests
# - Timeline
# - Attachments (screenshots, videos)
```

## Troubleshooting

### Issue: "Module not found"
```bash
# Ensure virtual environment is activated
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Playwright browsers not installed"
```bash
playwright install --with-deps chromium
```

### Issue: "Connection refused" (can't reach app)
```bash
# Check BASE_URL in .env
cat .env
# Or set manually
export BASE_URL=http://localhost:3000
pytest -v
```

### Issue: "Tests timeout"
```bash
# Increase timeout in .env
TIMEOUT=60000  # 60 seconds

# Or run with longer timeout
pytest --timeout=60 -v
```

## Next Steps

1. **Read [README.md](README.md)** - Full documentation
2. **Read [ARCHITECTURE.md](ARCHITECTURE.md)** - Technical details
3. **Read [CONTRIBUTING.md](CONTRIBUTING.md)** - Writing tests guide
4. **Explore [pages/](pages/)** - See example page objects
5. **Explore [tests/](tests/)** - See example tests
6. **Watch Playwright docs** - https://playwright.dev/python/

## Tips for Success

✅ **Always:**
- Use async/await
- Use page objects
- Check logs: `logs/test_execution.log`
- Review failures with Allure
- Run locally before pushing

❌ **Never:**
- Use `time.sleep()`
- Hardcode values (use .env)
- Skip logging
- Create test dependencies
- Ignore framework conventions

## Getting Help

1. **Check logs** - `logs/test_execution.log`
2. **View screenshots** - Check failures visually
3. **Run test with debug** - `pytest -v -s`
4. **Check Playwright docs** - https://playwright.dev/
5. **Ask in team chat** - Describe the issue

## Example Test Flow

```python
@pytest.mark.smoke
async def test_user_can_create_event(events_page: EventsPage):
    """User should be able to create a basic event."""
    
    # Navigate to events page
    await events_page.navigate_to_events()
    
    # Verify page loaded
    assert await events_page.is_create_event_page_visible()
    
    # Fill event details
    await events_page.fill_event_title("Test Event")
    await events_page.select_event_type("public")
    
    # Create event
    await events_page.create_event()
    
    # Verify success
    assert True  # Adjust based on success page
```

## Performance Tips

- Run smoke tests first (quick validation)
- Use `--headed` only for debugging
- Run on CI/CD without headed mode
- Parallel execution: Use pytest-xdist (`pytest -n auto`)
- Use context manager for browser reuse

## Video Walkthrough

See framework in action:
1. Test execution: `pytest -v`
2. Allure report: `allure serve allure-results`
3. Video playback in report
4. Trace inspection in browser

---

**You're all set! Start writing tests and automating away! 🚀**

For detailed documentation, see [README.md](README.md)
