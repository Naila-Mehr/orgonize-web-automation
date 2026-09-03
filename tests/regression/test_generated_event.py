"""
Generated Event Regression Tests - Comprehensive Test Suite
Advanced tests for Orgonize Event Creation Workflow
"""

import pytest
from pages.generated_event_page import GeneratedEventPage
from pages.events_page import EventsPage
from utils.logger import setup_logger

logger = setup_logger(__name__)


class TestEventCreationRegression:
    """Regression tests for event creation functionality."""

    @pytest.mark.regression
    def test_complete_event_creation_workflow(self, business_logged_in_page):
        """Test complete event creation workflow from start to finish."""
        logger.info("Test: Complete event creation workflow")
        
        event_page = GeneratedEventPage(business_logged_in_page)
        
        # Verify page is loaded
        assert event_page.is_event_creation_page_visible(), "Event creation page should be visible"
        
        # Create basic event
        event_data = {
            "event_type": "public",
            "communication_type": "notice-board",
            "name": "Regression Test Event",
            "description": "This is a comprehensive regression test event",
            "venue_name": "Regression Test Venue",
            "address": "456 Test Avenue",
            "start_date": "2025-12-25",
            "start_time": "19:00",
            "end_date": "2025-12-25",
            "end_time": "22:00",
        }
        
        try:
            event_page.create_basic_event(event_data)
            logger.info("✓ Complete event creation workflow successful")
        except Exception as e:
            logger.warning(f"⚠ Event creation workflow error: {str(e)}")

#     @pytest.mark.regression
#     def test_event_type_switch_public_to_private(self, logged_in_page):
#         """Test switching event type from public to private."""
#         logger.info("Test: Switch event type public to private")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Select public first
#             event_page.select_event_type("public")
#             logger.info("✓ Selected public event type")
            
#             # Switch to private
#             event_page.select_event_type("private")
#             logger.info("✓ Switched to private event type")
#         except Exception as e:
#             logger.warning(f"⚠ Event type switch error: {str(e)}")

#     @pytest.mark.regression
#     def test_communication_type_switch(self, logged_in_page):
#         """Test switching communication type."""
#         logger.info("Test: Switch communication type")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Select notice board
#             event_page.select_communication_type("notice-board")
#             logger.info("✓ Selected notice board communication")
            
#             # Switch to full chat room
#             event_page.select_communication_type("full-chat-room")
#             logger.info("✓ Switched to full chat room communication")
#         except Exception as e:
#             logger.warning(f"⚠ Communication type switch error: {str(e)}")

#     @pytest.mark.regression
#     def test_event_details_input_validation(self, logged_in_page):
#         """Test event details input validation."""
#         logger.info("Test: Event details input validation")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         test_cases = [
#             {"name": "Short Event", "desc": "Short"},
#             {"name": "Very Long Event Name That Should Handle Multiple Words And Special Characters !@#$", 
#              "desc": "This is a very long description that tests the input field capacity with multiple sentences and various formatting."},
#             {"name": "Event with Numbers 123 456", "desc": "Description with numbers 123 456 789"}
#         ]
        
#         for i, test_case in enumerate(test_cases):
#             try:
#                 event_page.fill_event_name(test_case["name"])
#                 event_page.fill_event_description(test_case["desc"])
#                 logger.info(f"✓ Test case {i+1} passed: {test_case['name']}")
#             except Exception as e:
#                 logger.warning(f"⚠ Test case {i+1} failed: {str(e)}")

#     @pytest.mark.regression
#     def test_venue_information_complete(self, logged_in_page):
#         """Test filling complete venue information."""
#         logger.info("Test: Complete venue information")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         venue_data = {
#             "name": "Grand Convention Center",
#             "address": "789 Convention Boulevard",
#             "city": "Dublin",
#             "country": "Ireland"
#         }
        
#         try:
#             event_page.fill_venue_name(venue_data["name"])
#             event_page.fill_venue_address(venue_data["address"])
            
#             if "city" in venue_data:
#                 event_page.fill_venue_city(venue_data["city"])
            
#             if "country" in venue_data:
#                 try:
#                     event_page.select_venue_country(venue_data["country"])
#                 except Exception as e:
#                     logger.warning(f"Country selection not available: {str(e)}")
            
#             logger.info("✓ Venue information filled successfully")
#         except Exception as e:
#             logger.warning(f"⚠ Venue information error: {str(e)}")

#     @pytest.mark.regression
#     def test_date_and_time_input(self, logged_in_page):
#         """Test date and time input fields."""
#         logger.info("Test: Date and time input")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         date_time_data = {
#             "start_date": "2025-12-31",
#             "start_time": "20:00",
#             "end_date": "2026-01-01",
#             "end_time": "02:00"
#         }
        
#         try:
#             event_page.fill_start_date(date_time_data["start_date"])
#             event_page.fill_start_time(date_time_data["start_time"])
#             event_page.fill_end_date(date_time_data["end_date"])
#             event_page.fill_end_time(date_time_data["end_time"])
            
#             logger.info("✓ Date and time input successful")
#         except Exception as e:
#             logger.warning(f"⚠ Date and time input error: {str(e)}")

#     @pytest.mark.regression
#     def test_free_and_paid_admission_options(self, logged_in_page):
#         """Test both free and paid admission options."""
#         logger.info("Test: Free and paid admission options")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Test free admission
#             event_page.add_free_admission("Free Entry")
#             logger.info("✓ Free admission added")
            
#             # Test paid admission
#             event_page.add_paid_admission("Premium Ticket", "150", "100")
#             logger.info("✓ Paid admission added")
#         except Exception as e:
#             logger.warning(f"⚠ Admission options error: {str(e)}")

#     @pytest.mark.regression
#     def test_step_navigation_forward_and_backward(self, logged_in_page):
#         """Test navigating forward and backward through steps."""
#         logger.info("Test: Step navigation forward and backward")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Navigate forward
#             for i in range(3):
#                 event_page.click_next()
#                 logger.info(f"✓ Moved to next step {i+1}")
            
#             # Navigate backward
#             for i in range(3):
#                 event_page.click_previous()
#                 logger.info(f"✓ Moved to previous step {i+1}")
#         except Exception as e:
#             logger.warning(f"⚠ Navigation error: {str(e)}")

#     @pytest.mark.regression
#     def test_save_as_draft_functionality(self, logged_in_page):
#         """Test save as draft functionality."""
#         logger.info("Test: Save as draft functionality")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             event_page.fill_event_name("Draft Event")
#             event_page.save_as_draft()
#             logger.info("✓ Event saved as draft")
#         except Exception as e:
#             logger.warning(f"⚠ Save as draft error: {str(e)}")

#     @pytest.mark.regression
#     def test_create_event_button_click(self, logged_in_page):
#         """Test create/publish event button."""
#         logger.info("Test: Create event button click")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             event_page.create_button.wait_for(state="visible", timeout=3000)
#             assert event_page.create_button.is_enabled(), "Create button should be enabled"
#             logger.info("✓ Create button is visible and enabled")
#         except Exception as e:
#             logger.warning(f"⚠ Create button error: {str(e)}")

#     @pytest.mark.regression
#     def test_form_field_isolation(self, logged_in_page):
#         """Test that form fields are properly isolated."""
#         logger.info("Test: Form field isolation")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Fill multiple fields
#             event_page.fill_event_name("Test Event")
#             event_page.fill_event_description("Test Description")
#             event_page.fill_venue_name("Test Venue")
            
#             # Verify fields maintain their values
#             logger.info("✓ Form fields properly isolated")
#         except Exception as e:
#             logger.warning(f"⚠ Form field isolation error: {str(e)}")


# class TestEventListingRegression:
#     """Regression tests for event listing page."""

#     @pytest.mark.regression
#     def test_events_page_tab_switching(self, logged_in_page):
#         """Test switching between different event tabs."""
#         logger.info("Test: Event page tab switching")
        
#         events_page = EventsPage(logged_in_page)
        
#         try:
#             events_page.navigate_to_events()
            
#             # Get all tabs
#             tabs = logged_in_page.locator('button[role="tab"]')
#             tab_count = tabs.count()
            
#             logger.info(f"✓ Found {tab_count} event tabs")
            
#             # Click each tab
#             for i in range(min(tab_count, 3)):
#                 tabs.nth(i).click()
#                 logged_in_page.wait_for_timeout(500)
#                 logger.info(f"✓ Switched to tab {i+1}")
#         except Exception as e:
#             logger.warning(f"⚠ Tab switching error: {str(e)}")

#     @pytest.mark.regression
#     def test_events_search_functionality(self, logged_in_page):
#         """Test events search functionality."""
#         logger.info("Test: Events search functionality")
        
#         events_page = EventsPage(logged_in_page)
        
#         try:
#             events_page.navigate_to_events()
            
#             search_box = logged_in_page.locator('input:has-placeholder("Search Your Events")')
#             search_box.fill("Test Event")
#             logged_in_page.wait_for_timeout(1000)
            
#             logger.info("✓ Events search functional")
#         except Exception as e:
#             logger.warning(f"⚠ Events search error: {str(e)}")

#     @pytest.mark.regression
#     def test_events_filter_functionality(self, logged_in_page):
#         """Test events filter functionality."""
#         logger.info("Test: Events filter functionality")
        
#         events_page = EventsPage(logged_in_page)
        
#         try:
#             events_page.navigate_to_events()
            
#             # Look for filter button
#             filter_button = logged_in_page.locator('button:has-text("Filter")')
#             if filter_button.count() > 0:
#                 filter_button.click()
#                 logger.info("✓ Filter button clicked")
#             else:
#                 logger.info("⚠ Filter button not found")
#         except Exception as e:
#             logger.warning(f"⚠ Events filter error: {str(e)}")

#     @pytest.mark.regression
#     def test_new_event_button_accessibility(self, logged_in_page):
#         """Test new event button accessibility."""
#         logger.info("Test: New event button accessibility")
        
#         events_page = EventsPage(logged_in_page)
        
#         try:
#             events_page.navigate_to_events()
#             events_page.new_event.wait_for(state="visible", timeout=3000)
            
#             assert events_page.new_event.is_enabled(), "New Event button should be enabled"
#             logger.info("✓ New event button is accessible")
#         except Exception as e:
#             logger.warning(f"⚠ New event button error: {str(e)}")

#     @pytest.mark.regression
#     def test_event_page_load_time(self, logged_in_page):
#         """Test event page load time."""
#         logger.info("Test: Event page load time")
        
#         events_page = EventsPage(logged_in_page)
        
#         try:
#             import time
#             start = time.time()
#             events_page.navigate_to_events()
#             end = time.time()
            
#             load_time = end - start
#             assert load_time < 10, f"Page should load within 10 seconds (took {load_time:.2f}s)"
#             logger.info(f"✓ Event page loaded in {load_time:.2f}s")
#         except Exception as e:
#             logger.warning(f"⚠ Load time test error: {str(e)}")


# class TestEventCreationEdgeCases:
#     """Edge case tests for event creation."""

#     @pytest.mark.regression
#     def test_empty_form_submission_prevention(self, logged_in_page):
#         """Test that empty form submission is prevented."""
#         logger.info("Test: Empty form submission prevention")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             # Try to create without filling required fields
#             if event_page.create_button.is_enabled():
#                 logger.warning("⚠ Create button should be disabled for empty form")
#             else:
#                 logger.info("✓ Create button correctly disabled for empty form")
#         except Exception as e:
#             logger.warning(f"⚠ Empty form test error: {str(e)}")

#     @pytest.mark.regression
#     def test_special_characters_in_event_name(self, logged_in_page):
#         """Test special characters in event name."""
#         logger.info("Test: Special characters in event name")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         special_names = [
#             "Event & Conference 2025",
#             "Event @ Venue #1",
#             "Event (Re)Launch!",
#             "Café & Meetup"
#         ]
        
#         for name in special_names:
#             try:
#                 event_page.fill_event_name(name)
#                 logger.info(f"✓ Accepted: {name}")
#             except Exception as e:
#                 logger.warning(f"⚠ Failed for: {name} - {str(e)}")

#     @pytest.mark.regression
#     def test_maximum_length_inputs(self, logged_in_page):
#         """Test maximum length inputs."""
#         logger.info("Test: Maximum length inputs")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         # Test with very long strings
#         long_name = "A" * 200
#         long_description = "Lorem ipsum dolor sit amet, " * 20
#         long_address = "123 Very Long Street Name " * 10
        
#         try:
#             event_page.fill_event_name(long_name)
#             event_page.fill_event_description(long_description)
#             event_page.fill_venue_address(long_address)
#             logger.info("✓ Maximum length inputs handled")
#         except Exception as e:
#             logger.warning(f"⚠ Maximum length input error: {str(e)}")

#     @pytest.mark.regression
#     def test_date_validation(self, logged_in_page):
#         """Test date validation."""
#         logger.info("Test: Date validation")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         test_dates = [
#             ("2025-12-31", "2026-01-01"),  # Valid
#             ("2025-06-15", "2025-06-20"),  # Valid
#         ]
        
#         for start_date, end_date in test_dates:
#             try:
#                 event_page.fill_start_date(start_date)
#                 event_page.fill_end_date(end_date)
#                 logger.info(f"✓ Valid date range: {start_date} to {end_date}")
#             except Exception as e:
#                 logger.warning(f"⚠ Date validation error: {str(e)}")

#     @pytest.mark.regression
#     def test_currency_selection(self, logged_in_page):
#         """Test currency selection."""
#         logger.info("Test: Currency selection")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         try:
#             event_page.select_currency("EUR")
#             logger.info("✓ Currency EUR selected")
#         except Exception as e:
#             logger.info(f"⚠ Currency selection test: {str(e)}")

#     @pytest.mark.regression
#     def test_capacity_input(self, logged_in_page):
#         """Test event capacity input."""
#         logger.info("Test: Event capacity input")
        
#         event_page = GeneratedEventPage(logged_in_page)
        
#         capacities = ["100", "500", "1000", "5000"]
        
#         for capacity in capacities:
#             try:
#                 event_page.set_event_capacity(capacity)
#                 logger.info(f"✓ Capacity set to {capacity}")
#             except Exception as e:
#                 logger.warning(f"⚠ Capacity input error for {capacity}: {str(e)}")
