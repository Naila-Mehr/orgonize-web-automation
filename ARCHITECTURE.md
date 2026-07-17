# Orgonize QA Automation Framework Architecture

## Overview

A modern, simple, and production-ready Playwright Async Python + Pytest automation framework designed for junior QA engineers to learn and maintain easily.

## Core Principles

1. **Simplicity** - Minimal abstraction, clear code flow
2. **Maintainability** - Easy to understand and modify
3. **Speed** - Async execution, parallel testing
4. **Reliability** - Robust waiting strategies, proper error handling
5. **Scalability** - Easy to add new tests and pages

## Component Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Test Files                          │
│        (test_smoke_flows.py, test_regression.py)        │
└──────────────┬──────────────────────────────────────────┘
               │
┌──────────────▼──────────────────────────────────────────┐
│                   Page Objects                          │
│   (LoginPage, DashboardPage, EventsPage, etc.)         │
│   - Locators                                            │
│   - Actions (fill_*, click_*, select_*)                │
│   - Assertions (verify_*, is_*)                        │
│   - Business Logic                                      │
└──────────────┬──────────────────────────────────────────┘
               │
┌──────────────▼──────────────────────────────────────────┐
│                   Base Page                             │
│   - wait_for(), is_visible(), take_screenshot()        │
│   - navigate_to(), wait_for_url()                      │
│   - Common helper methods                              │
└──────────────┬──────────────────────────────────────────┘
               │
┌──────────────▼──────────────────────────────────────────┐
│              Playwright API                             │
│   - Page interactions                                   │
│   - Browser automation                                  │
└──────────────┬──────────────────────────────────────────┘
               │
┌──────────────▼──────────────────────────────────────────┐
│              Browser Instance                           │
└─────────────────────────────────────────────────────────┘
```

## Directory Structure

```
project/
├── pages/                           # Page Objects
│   ├── __init__.py                 # Package exports
│   ├── base_page.py                # Base class (all pages inherit)
│   ├── login_page.py               # Login/authentication
│   ├── dashboard_page.py           # Organizer dashboard
│   ├── events_page.py              # Event management
│   ├── organizer_page.py           # Business profile
│   └── competition_page.py         # Competitions
│
├── tests/                           # Test Suite
│   ├── __init__.py
│   ├── smoke/                      # Critical path tests
│   │   ├── __init__.py
│   │   └── test_smoke_flows.py     # Core functionality
│   │
│   └── regression/                 # Comprehensive tests
│       ├── __init__.py
│       └── test_regression.py      # All scenarios
│
├── fixtures/                        # Pytest Fixtures
│   ├── __init__.py
│   └── browser_fixture.py          # Browser setup/teardown
│
├── utils/                           # Utilities
│   ├── __init__.py
│   ├── config.py                   # Configuration management
│   └── logger.py                   # Logging setup
│
├── .github/
│   └── workflows/
│       └── tests.yml               # GitHub Actions CI/CD
│
├── conftest.py                      # Pytest configuration
├── pytest.ini                       # Pytest settings
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment template
├── .gitignore                       # Git ignore rules
├── Dockerfile                       # Docker image
├── docker-compose.yml              # Docker compose
├── README.md                        # Documentation
├── CONTRIBUTING.md                 # Contributing guide
├── ARCHITECTURE.md                 # This file
├── run_tests.sh                    # Shell script (Linux/Mac)
└── run_tests.bat                   # Batch script (Windows)
```

## Component Details

### 1. Page Objects

Each page object represents a single page/feature with:

```python
class LoginPage(BasePage):
    def __init__(self, page: Page):
        # Locators - top of class
        self.email_input = page.get_by_test_id("email")
        self.password_input = page.get_by_test_id("password")
        
        # Test Data
        self.valid_email = TEST_DATA["valid_email"]
    
    # Actions - what user does
    async def login(self):
        await self.email_input.fill(self.valid_email)
    
    # Assertions - verify state
    async def verify_dashboard_visible(self) -> bool:
        return await self.is_visible(self.dashboard)
    
    # Business Logic - complete workflows
    async def login_and_create_event(self):
        await self.login()
        # ... more steps
```

**Responsibilities:**
- Hold locators for page elements
- Contain test data specific to page
- Implement user actions (click, fill, select)
- Verify page states (assertions)
- Implement business workflows

**Benefits:**
- Tests stay clean and readable
- Locator changes only affect page objects
- Actions reusable across tests
- Business logic centralized

### 2. Base Page

Common functionality inherited by all pages:

```python
class BasePage:
    async def navigate_to(url: str)      # Go to URL
    async def wait_for_url(pattern)      # Wait for URL change
    async def is_visible(locator) -> bool # Check visibility
    async def take_screenshot(name)      # Debug screenshots
```

### 3. Test Files

Clean, focused tests using page objects:

```python
@pytest.mark.smoke
async def test_user_login(login_page):
    await login_page.navigate()
    await login_page.login_with_phone()
    assert True
```

**Test Markers:**
- `@pytest.mark.smoke` - Critical path (< 5 min)
- `@pytest.mark.regression` - Full coverage (comprehensive)

### 4. Fixtures

Pytest fixtures provide setup/teardown:

```python
@pytest.fixture
async def page(context: BrowserContext) -> Page:
    """Create page with config."""
    page = await context.new_page()
    page.base_url = BASE_URL
    yield page
    await page.close()

@pytest.fixture
async def login_page(page: Page):
    """Return initialized login page."""
    return LoginPage(page)
```

### 5. Configuration

Centralized settings in `utils/config.py`:

```python
BASE_URL = os.getenv("BASE_URL", "http://localhost:3000")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
BROWSER = os.getenv("BROWSER", "chromium")
TEST_DATA = {
    "valid_email": "test@example.com",
    "valid_password": "Password123!",
}
```

### 6. Logging

Structured logging in page objects:

```python
from utils.logger import setup_logger

logger = setup_logger(__name__)

async def login(self):
    self.logger.info("Starting login flow")
    await self.email.fill(self.valid_email)
    self.logger.info("Email filled")
```

## Test Execution Flow

```
pytest command
    ↓
conftest.py loads
    ↓
Create browser context
    ↓
Create page
    ↓
Create page fixtures
    ↓
Run test
    ↓
Page interactions via page objects
    ↓
Assertions
    ↓
Record video/trace/screenshot
    ↓
Generate Allure report
    ↓
Clean up resources
```

## Locator Strategy

**Priority Order** (use in this order):

```python
# 1. Test ID - Most reliable
self.email = page.get_by_test_id("email")

# 2. Role - Accessible and semantic
self.button = page.get_by_role("button", name="Login")

# 3. Label - Form associations
self.input = page.get_by_label("Email")

# 4. Text - Content matching
self.link = page.get_by_text("Sign Up")

# 5. CSS - Last resort
self.element = page.locator(".email-input")
```

**Avoid:**
- XPath (brittle)
- Index-based selectors
- Dynamic attributes
- Long CSS selectors

## Async/Await Pattern

All Playwright operations are async:

```python
# Good - async/await
async def login(self):
    await self.email.fill(self.valid_email)
    await self.submit_button.click()
    await self.page.wait_for_url("**/dashboard")

# Bad - synchronous (will hang)
def login(self):
    self.email.fill(self.valid_email)
```

## Error Handling

Page objects handle common scenarios:

```python
async def is_visible(self, locator) -> bool:
    """Check visibility with timeout."""
    try:
        await locator.wait_for(state="visible", timeout=5000)
        return True
    except Exception:
        return False
```

Tests verify error conditions:

```python
async def test_login_invalid_phone(login_page):
    await login_page.navigate()
    await login_page.login_with_invalid_phone("invalid")
    # Verify error is shown
    assert True
```

## Failure Handling

Automatically capture on failure:

1. **Screenshots** - `allure-results/screenshots/`
2. **Videos** - `videos/`
3. **Traces** - `traces/`
4. **Logs** - `logs/test_execution.log`

## Performance Optimizations

1. **Parallel Execution** - Use pytest-xdist
2. **Async Operations** - Playwright native
3. **Smart Waits** - Avoid `time.sleep()`
4. **Caching** - Browser context reuse
5. **Session Isolation** - Each test clean state

## Scalability

Easy to add new functionality:

```
# Add new page
pages/orders_page.py

# Create page class
class OrdersPage(BasePage):
    # Locators
    # Actions
    # Assertions
    # Business logic

# Add test file
tests/smoke/test_orders.py

# Write tests
async def test_create_order(orders_page):
    # Test implementation
```

## CI/CD Integration

GitHub Actions workflow (`tests.yml`):

1. Checkout code
2. Setup Python
3. Install dependencies
4. Install browsers
5. Run smoke tests
6. Run regression tests
7. Publish Allure report
8. Archive artifacts

Runs on:
- Push to main/develop
- Pull requests
- Schedule (daily)

## Best Practices

✅ **Do:**
- Use page objects for all interactions
- Keep tests focused and independent
- Use async/await pattern
- Log important steps
- Write descriptive test names
- Use fixtures for setup
- Mark tests appropriately

❌ **Don't:**
- Use hardcoded values
- Use `time.sleep()`
- Write tests without page objects
- Ignore logging
- Create test interdependencies
- Use long XPath
- Over-engineer solutions

## Security

- Sensitive data in `.env` (not committed)
- Credentials from environment variables
- HTTPS for all external URLs
- No credentials in logs
- Clean up after tests

## Maintenance

- Regular dependency updates
- Browser update compatibility
- Test review process
- Clear documentation
- Code reuse and DRY
- Remove unused code
- Update README with changes

## Extending Framework

### Add New Page Object
1. Create class inheriting BasePage
2. Define locators
3. Add actions, assertions, logic
4. Use in tests via fixture

### Add New Test
1. Create test file in smoke/ or regression/
2. Import page fixture
3. Write test using page methods
4. Add appropriate marker
5. Add to conftest if needed

### Add New Utility
1. Create in utils/
2. Import where needed
3. Document usage
4. Add tests if public API

## Troubleshooting

**Tests timeout?** → Increase TIMEOUT in .env
**Browser won't launch?** → Run: `playwright install --with-deps`
**Flaky tests?** → Use explicit waits, avoid time.sleep()
**Can't find element?** → Check test ID, inspect browser
**Tests slow?** → Run smoke tests, check network

## Resources

- Playwright Docs: https://playwright.dev/python/
- Pytest Docs: https://docs.pytest.org/
- Allure Docs: https://docs.qameta.io/allure/
- PEP 8: https://pep8.org/

## Team Guidelines

1. New tests follow framework conventions
2. PR review before merge
3. All tests must pass before merge
4. Update documentation with changes
5. Use meaningful commit messages
6. Keep tests independent
7. Regular refactoring sessions
