"""
Base page object class with common functionality.
"""

from playwright.sync_api import Page, expect
from utils.logger import setup_logger

logger = setup_logger(__name__)


class BasePage:
    """Base class for all page objects."""

    def __init__(self, page: Page):
        """
        Initialize base page.

        Args:
            page: Playwright page instance
        """
        self.page = page
        self.logger = logger

    def navigate_to(self, url: str) -> None:
        """Navigate to URL (Sync)."""
        self.logger.info(f"Navigating to {url}")
        # Note: This keeps our 'domcontentloaded' fix active across the board
        self.page.goto(url, wait_until="domcontentloaded", )

    def click(self, locator: str) -> None:
        """Centralized click wrapper."""
        self.logger.info(f"Clicking element: {locator}")
        self.page.locator(locator).click()

    def fill(self, locator: str, value: str) -> None:
        """Centralized fill wrapper."""
        self.logger.info(f"Filling element {locator} with value")
        self.page.locator(locator).fill(value)

    def wait_for_url(self, url_pattern: str) -> None:
        """Wait for URL to match pattern (Sync)."""
        self.logger.info(f"Waiting for URL pattern: {url_pattern}")
        self.page.wait_for_url(url_pattern)

    def is_visible(self, locator) -> bool:
        """Check if element is visible (Sync)."""
        try:
            locator.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return False

    def take_screenshot(self, name: str) -> None:
        """Take screenshot for debugging (Sync)."""
        self.logger.info(f"Taking screenshot: {name}")
        self.page.screenshot(path=f"screenshots/{name}.png")

    def close(self) -> None:
        """Close page (Sync)."""
        self.page.close()