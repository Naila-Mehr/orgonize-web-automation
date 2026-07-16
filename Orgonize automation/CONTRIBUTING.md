# Contributing to Orgonize QA Automation Framework

Thank you for contributing! This document provides guidelines and best practices.

## Code Style

### Python Style Guide
- Follow PEP 8
- Use meaningful variable names
- Keep functions small and focused
- Maximum line length: 100 characters
- Use type hints where helpful

### Async/Await
- Always use `async`/`await` for page operations
- Never use `time.sleep()` - use Playwright waiting
- Use `await expect()` for assertions

### Imports
```python
# Standard library
import asyncio
from pathlib import Path

# Third party
import pytest
from playwright.async_api import Page

# Local
from pages.base_page import BasePage
from utils.logger import setup_logger
```

## Creating New Tests

### 1. Test File Naming
```
test_<feature>_<scenario>.py
```

### 2. Test Class Organization
```python
class Test<Feature><Scenario>:
    """Tests for <feature>."""
    
    @pytest.mark.smoke
    async def test_<action>_<expected_result>(self, page_fixture):
        """Brief description of what is being tested."""
```

### 3. Test Structure
```python
@pytest.mark.smoke
async def test_user_can_login(login_page):
    # Arrange
    await login_page.navigate()
    
    # Act
    await login_page.login_with_phone()
    
    # Assert
    assert True  # One clear assertion
```

## Creating New Page Objects

### File Structure
```python
"""
Page description.
"""

from playwright.async_api import Page
from pages.base_page import BasePage

class PageName(BasePage):
    """Page description."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        # Define all locators first
```

### Locator Priority
1. `get_by_test_id("id")` - **Preferred**
2. `get_by_role("button", name="Click")` - **Good**
3. `get_by_label("Label")` - **Acceptable**
4. `get_by_text("Text")` - **Last resort**
5. CSS Selector - **Avoid**

### Example Page Object
```python
class EventsPage(BasePage):
    """Event creation page."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        
        # Locators
        self.event_title = page.get_by_test_id("event-title")
        self.create_button = page.get_by_role("button", name="Create")
        
        # Test Data
        self.test_title = "Test Event"
    
    # Actions
    async def fill_event_title(self, title: str) -> None:
        """Fill event title."""
        self.logger.info(f"Filling title: {title}")
        await self.event_title.fill(title)
    
    # Assertions
    async def verify_page_visible(self) -> bool:
        """Verify page is loaded."""
        return await self.is_visible(self.event_title)
    
    # Business Logic
    async def create_event_and_publish(self, event_data: dict) -> None:
        """Complete event creation flow."""
        await self.fill_event_title(event_data["title"])
        # ... more steps
```

## Testing Guidelines

### Smoke Tests
- Test critical paths only
- Should run in < 5 minutes
- Mark with `@pytest.mark.smoke`
- Cover:
  - Login/Logout
  - Core workflows
  - Essential features

### Regression Tests
- Mark with `@pytest.mark.regression`
- Test positive and negative scenarios
- Include edge cases
- Test boundary values
- Cover error handling

### Edge Cases to Consider
- Empty fields
- Max/Min length values
- Special characters
- Duplicate entries
- Session timeout
- Network errors
- Concurrent actions
- Permission violations

## Assertion Best Practices

### Use Playwright Expect
```python
from playwright.async_api import expect

# Good
await expect(locator).to_be_visible()
await expect(locator).to_contain_text("Success")
await expect(locator).to_have_value("test@example.com")

# Avoid
assert await locator.is_visible()  # Less reliable
```

### One Assertion Per Test
```python
# Good
async def test_login_shows_dashboard(login_page):
    await login_page.login()
    assert await login_page.verify_dashboard_visible()

# Avoid - Multiple assertions
async def test_login_shows_dashboard(login_page):
    await login_page.login()
    assert await login_page.verify_dashboard_visible()
    assert await login_page.verify_user_name_visible()
```

## Logging

### Use Logger for Important Steps
```python
from utils.logger import setup_logger

logger = setup_logger(__name__)

async def login(self):
    self.logger.info("Starting login flow")
    await self.email.fill(self.valid_email)
    self.logger.info("Email filled")
    await self.password.fill(self.valid_password)
    self.logger.info("Password filled")
    await self.login_btn.click()
    self.logger.info("Login button clicked")
```

## Fixtures

### Using Built-in Fixtures
```python
# Page fixtures are automatically available
async def test_login(login_page: LoginPage):
    # login_page is already initialized
    pass

# Raw page fixture
async def test_custom(page: Page):
    # Raw Playwright page
    pass
```

### Creating Custom Fixtures
```python
# In conftest.py
@pytest.fixture
async def authenticated_user(login_page: LoginPage):
    """Fixture that returns logged-in user."""
    await login_page.navigate()
    await login_page.login_with_phone()
    return login_page
```

## Error Handling

### Handle Expected Errors
```python
async def test_login_with_invalid_phone(login_page):
    await login_page.navigate()
    
    try:
        await login_page.login_with_invalid_phone("invalid")
        # Verify error message
        await expect(login_page.error_message).to_be_visible()
    except Exception as e:
        logger.error(f"Test failed: {e}")
        raise
```

## Documentation

### Comment Non-Obvious Code
```python
# Good - Explains WHY
async def fill_event_title(self, title: str):
    """Fill event title with sanitization for special chars."""
    # Remove special characters that cause issues in API
    sanitized = title.replace("<", "").replace(">", "")
    await self.event_title.fill(sanitized)

# Avoid - States the obvious
async def fill_event_title(self, title: str):
    """Fill the event title field."""
    await self.event_title.fill(title)
```

### Docstring Format
```python
async def create_event(self, event_data: dict) -> None:
    """
    Create event with given data.
    
    Args:
        event_data: Dictionary with event information:
            - title: str
            - venue: str
            - start_date: str
            
    Raises:
        TimeoutError: If event creation times out
    """
```

## Review Checklist

Before submitting a PR:

- [ ] Tests pass: `pytest -v`
- [ ] No hardcoded values (use fixtures/config)
- [ ] Proper logging in place
- [ ] Follows naming conventions
- [ ] Page objects used instead of direct locators in tests
- [ ] Async/await used correctly
- [ ] No `time.sleep()` usage
- [ ] Comments explain WHY, not WHAT
- [ ] Test marks added (@pytest.mark.smoke/regression)
- [ ] README updated if adding features
- [ ] No sensitive data in code

## Running Tests Locally

```bash
# Setup
./run_tests.sh setup

# Smoke tests
./run_tests.sh smoke

# Specific test
pytest tests/smoke/test_smoke_flows.py::TestLoginSmoke::test_login_page_displays -v

# With debug
./run_tests.sh smoke --debug

# Headed mode (see browser)
./run_tests.sh smoke --headed
```

## Common Mistakes to Avoid

### ❌ Hardcoded Values
```python
# Bad
await page.get_by_test_id("email").fill("test@example.com")

# Good
await self.email.fill(self.valid_email)
```

### ❌ Using time.sleep()
```python
# Bad
import time
time.sleep(2)

# Good
await self.page.wait_for_selector("[data-testid='success-message']")
```

### ❌ Chained Assertions
```python
# Bad
assert condition1
assert condition2
assert condition3

# Good
@pytest.mark.parametrize("condition", [condition1, condition2, condition3])
async def test_conditions(condition):
    assert condition
```

### ❌ Ignoring Logging
```python
# Bad
await page.click("button")

# Good
self.logger.info("Clicking submit button")
await self.submit_button.click()
```

## Getting Help

1. Check existing issues in the repository
2. Review the README.md for common issues
3. Check Playwright documentation: https://playwright.dev
4. Ask in team chat or create an issue

## Thank You!

Your contributions help make this framework better for everyone. Thank you for improving the Orgonize QA automation!
