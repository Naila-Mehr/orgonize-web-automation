import time
import json
import pytest
from pages.login_page import LoginPage
from pages.business_login_page import BusinessLoginPage
from pages.events_page import EventsPage
from utils.config import EVENT_DATA_PATH

def load_event_test_data():
    """Reads data using the path provided by config.py"""
    with open(EVENT_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

class TestLoginRegression:
    """Regression tests for login functionality."""

    @pytest.mark.flaky(reruns=5, reruns_delay=2)
    def test_login(self,business_logged_in_page):   
        assert True 

    @pytest.mark.regression
    @pytest.mark.parametrize("event", load_event_test_data())
    def test_event_creation(self, events_page: EventsPage , event: dict):
        """Test event  navigation."""
        events_page.navigate_to_events()
        events_page.select_system_type(event)
        events_page.select_event_type(event)
        events_page.select_communication_type(event)
        events_page.enable_event_sharing()
        events_page.fill_event_name(event)
        events_page.fill_event_description(event)
        events_page.set_no_age_restriction()
        events_page.set_no_capacity_limit()
        events_page.select_event_category(event)
        
        

        assert True

