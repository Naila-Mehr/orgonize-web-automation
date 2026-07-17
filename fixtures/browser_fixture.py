"""
Browser fixture for Playwright sync tests.
"""

import pytest
from pathlib import Path
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from utils.config import BASE_URL, HEADLESS, BROWSER, TIMEOUT, SCREENSHOTS_DIR, VIDEOS_DIR, TRACES_DIR , SLOWMO
from utils.logger import setup_logger
from typing import Generator

logger = setup_logger(__name__)

@pytest.fixture(scope="session")
def browser() -> Generator[Browser, None, None]:
    """
    Create browser instance for test session.

    Yields:
        Browser instance
    """
    logger.info(f"Starting {BROWSER} browser")
    with sync_playwright() as p:
        if BROWSER == "chromium":
            # Setting headless equal to your config file choice
            browser = getattr(p, BROWSER).launch(headless=False)
        elif BROWSER == "firefox":
            browser = p.firefox.launch(headless=HEADLESS)
        else:
            browser = p.webkit.launch(headless=HEADLESS)

        yield browser

        logger.info("Closing browser")
        browser.close()


@pytest.fixture(scope="session")
def context(browser: Browser) -> Generator[BrowserContext, None, None]:
    """
    Create browser context with recording, tracing, and desktop emulation.

    Args:
        browser: Browser instance

    Yields:
        BrowserContext instance
    """
    logger.info("Creating browser context with desktop configurations")

    # A standard Windows Desktop Chrome user agent string to force desktop behaviors
    desktop_user_agent = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )

    # Converted to sync and configured for 1920x1080 resolution
    context = browser.new_context(
        viewport={"width": 1440, "height":768},
        user_agent=desktop_user_agent,
        is_mobile=False,
        has_touch=False,
        record_video_dir=str(VIDEOS_DIR),
        record_har_path=str(TRACES_DIR / "trace.har"),
    )
    # to close assests to make it faster
    context.route(
        "**/*",
        lambda route: (
            route.abort()
            if route.request.resource_type in ["image", "font", "media"]
            else route.continue_()
        ),
    )

    context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    context.tracing.stop(path=str(TRACES_DIR / "trace.zip"))
    logger.info("Closing browser context")
    context.close()


@pytest.fixture(scope="session")
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """
    Create page instance with base URL.

    Args:
        context: BrowserContext instance

    Yields:
        Page instance
    """
    logger.info(f"Creating page with base URL: {BASE_URL}")
    page = context.new_page()
    page.base_url = BASE_URL
    page.set_default_timeout(TIMEOUT)

    yield page

    logger.info("Closing page")
    page.close()