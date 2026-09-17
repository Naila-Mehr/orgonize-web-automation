"""
Pytest configuration file.
"""

import os
import json
import pytest
from pathlib import Path
from fixtures.browser_fixture import browser, context, page
from pages.competitions_page import CompetitionsPage
from pages.login_page import LoginPage
from pages.business_login_page import BusinessLoginPage
from pages.generated_event_page import GeneratedEventPage
# from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from pages.Other_Ticket_Provider import OtherTicketPage
# from pages.organizer_page import OrganizerPage
# from pages.competition_page import CompetitionPage
# from pages.home_page import HomePage
# from pages.event_detail_page import EventDetailPage
# from pages.search_page import SearchPage
from utils.config import SCREENSHOTS_DIR, TEST_DATA_DIR
from utils.logger import setup_logger

logger = setup_logger(__name__)


def pytest_configure(config):
    """
    Configure pytest with custom markers.
    """
    config.addinivalue_line("markers", "smoke: smoke tests for critical features")
    config.addinivalue_line("markers", "regression: regression tests for full coverage")
    config.addinivalue_line("markers", "edge_case: edge case tests")


# --- REMOVED: event_loop fixture (No longer needed for sync tests) ---


@pytest.fixture
def login_page(page):
    """Login page fixture (Sync)."""
    return LoginPage(page)

@pytest.fixture
def business_login_page(page):
    """Login page fixture (Sync)."""
    return BusinessLoginPage(page)


# @pytest.fixture
# def dashboard_page(page):
#     """Dashboard page fixture (Sync)."""
#     return DashboardPage(page)


@pytest.fixture
def events_page(page):
    """Events page fixture (Sync)."""
    return EventsPage(page)

@pytest.fixture
def other_events_page(page):
    """Other Ticket Provider page fixture (Sync)."""
    return OtherTicketPage(page)


@pytest.fixture
def generated_event_page(page):
    """Generated event page fixture (Sync)."""
    return GeneratedEventPage(page)


@pytest.fixture
def logged_in_page(page, login_page: LoginPage):
    """
    Logged in page fixture (Sync).
    
    Completes the full login workflow and returns the page instance.
    This fixture ensures the user is authenticated before tests run.
    """
    login_page.navigate()
    login_page.complete_login_workflow()
    logger.info("User successfully logged in")
    return page


#will use by all test file
@pytest.fixture(scope="Module")
def business_logged_in_page(logged_in_page, business_login_page):

    business_login_page.select_business()

    logger.info("Business selected successfully")

    return logged_in_page

# @pytest.fixture
# def organizer_page(page):
#     """Organizer page fixture (Sync)."""
#     return OrganizerPage(page)


@pytest.fixture
def competitions_page(page):
    """Competition page fixture (Sync)."""
    return CompetitionsPage(page)


@pytest.fixture
def competition_data():
    """Load general competition values from JSON test data."""
    data_path = TEST_DATA_DIR / "competition_data.json"
    with data_path.open(encoding="utf-8") as file:
        return json.load(file)


# @pytest.fixture
# def home_page(page):
#     """Home page fixture (Sync)."""
#     return HomePage(page)


# @pytest.fixture
# def event_detail_page(page):
#     """Event detail page fixture (Sync)."""
#     return EventDetailPage(page)


# @pytest.fixture
# def search_page(page):
#     """Search page fixture (Sync)."""
#     return SearchPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Take screenshot on test failure natively using Sync API.
    """
    outcome = yield
    report = outcome.get_result()

    if report.failed and call.when == "call":
        logger.error(f"Test failed: {item.name}")

        # Grab the sync page instance from the test arguments
        page_instance = item.funcargs.get("page")
        if page_instance:
            try:
                # Ensure the screenshots directory exists
                save_dir = Path(SCREENSHOTS_DIR) if 'SCREENSHOTS_DIR' in globals() else Path("artifacts/screenshots")
                save_dir.mkdir(parents=True, exist_ok=True)

                screenshot_path = save_dir / f"{item.name}.png"
                page_instance.screenshot(path=str(screenshot_path), full_page=True)
                logger.info(f"Saved failure screenshot to: {screenshot_path}")
            except Exception as e:
                logger.error(f"Failed to capture screenshot: {e}")


def pytest_collection_modifyitems(config, items):
    """
    Modify test items during collection.
    """
    # --- CLEANED: Removed the forced asyncio marker injection ---
    pass