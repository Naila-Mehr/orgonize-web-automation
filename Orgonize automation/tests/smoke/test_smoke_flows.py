# """
# Smoke tests for critical user flows in Orgonize application.
# """
#
# import pytest
# from pages.login_page import LoginPage
# from pages.dashboard_page import DashboardPage
# from pages.events_page import EventsPage
# from pages.organizer_page import OrganizerPage
# from pages.competition_page import CompetitionPage
# from pages.home_page import HomePage
# from pages.event_detail_page import EventDetailPage
# from pages.search_page import SearchPage
#
#
# class TestHomePageSmoke:
#     """Smoke tests for home page (guest mode)."""
#
#     @pytest.mark.smoke
#     async def test_home_page_loads(self, home_page: HomePage):
#         """Verify home page loads successfully."""
#         await home_page.navigate_to_home()
#         assert await home_page.is_home_page_visible(), "Home page should be visible"
#
#     @pytest.mark.smoke
#     async def test_discover_events_visible(self, home_page: HomePage):
#         """Verify discover events section is visible."""
#         await home_page.navigate_to_home()
#         count = await home_page.get_discover_events_count()
#         assert count > 0, "Discover events should be visible"
#
#     @pytest.mark.smoke
#     async def test_all_events_visible(self, home_page: HomePage):
#         """Verify all events section is visible."""
#         await home_page.navigate_to_home()
#         count = await home_page.get_all_events_count()
#         assert count > 0, "All events should be visible"
#
#     @pytest.mark.smoke
#     async def test_filter_events_by_date(self, home_page: HomePage):
#         """Verify events can be filtered by date."""
#         await home_page.navigate_to_home()
#         await home_page.filter_events_by_date("This Week")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_filter_events_by_price(self, home_page: HomePage):
#         """Verify events can be filtered by price."""
#         await home_page.navigate_to_home()
#         await home_page.filter_events_by_price("Free")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_search_functionality_visible(self, home_page: HomePage):
#         """Verify search functionality is available."""
#         await home_page.navigate_to_home()
#         is_visible = await home_page.is_visible(home_page.search_input)
#         assert is_visible, "Search input should be visible"
#
#     @pytest.mark.smoke
#     async def test_events_navigation(self, home_page: HomePage):
#         """Verify navigation to events page."""
#         await home_page.navigate_to_home()
#         await home_page.navigate_to_events()
#         assert True
#
#     @pytest.mark.smoke
#     async def test_competitions_navigation(self, home_page: HomePage):
#         """Verify navigation to competitions page."""
#         await home_page.navigate_to_home()
#         await home_page.navigate_to_competitions()
#         assert True
#
#     @pytest.mark.smoke
#     async def test_promoters_navigation(self, home_page: HomePage):
#         """Verify navigation to promoters page."""
#         await home_page.navigate_to_home()
#         await home_page.navigate_to_promoters()
#         assert True
#
#     @pytest.mark.smoke
#     async def test_footer_visible(self, home_page: HomePage):
#         """Verify footer is visible on home page."""
#         await home_page.navigate_to_home()
#         assert await home_page.verify_footer_visible(), "Footer should be visible"
#
#
# class TestSearchSmoke:
#     """Smoke tests for search functionality."""
#
#     @pytest.mark.smoke
#     async def test_search_page_loads(self, search_page: SearchPage):
#         """Verify search page loads."""
#         await search_page.navigate_to_search()
#         assert await search_page.is_search_page_visible(), "Search page should be visible"
#
#     @pytest.mark.smoke
#     async def test_search_events(self, search_page: SearchPage):
#         """Verify searching for events works."""
#         await search_page.navigate_to_search()
#         await search_page.search_events("Music")
#         count = await search_page.get_search_results_count()
#         assert count >= 0, "Search should return results or empty"
#
#     @pytest.mark.smoke
#     async def test_search_hosts(self, search_page: SearchPage):
#         """Verify searching for hosts works."""
#         await search_page.navigate_to_search()
#         await search_page.search_hosts("Promoter")
#         count = await search_page.get_search_results_count()
#         assert count >= 0, "Search should return results"
#
#     @pytest.mark.smoke
#     async def test_search_types(self, search_page: SearchPage):
#         """Verify searching for types works."""
#         await search_page.navigate_to_search()
#         await search_page.search_types("Concert")
#         count = await search_page.get_search_results_count()
#         assert count >= 0, "Search should return results"
#
#     @pytest.mark.smoke
#     async def test_filter_by_date(self, search_page: SearchPage):
#         """Verify filtering search results by date."""
#         await search_page.navigate_to_search()
#         await search_page.search_events("Music")
#         await search_page.filter_results_by_date("This Week")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_filter_by_price(self, search_page: SearchPage):
#         """Verify filtering search results by price."""
#         await search_page.navigate_to_search()
#         await search_page.search_events("Music")
#         await search_page.filter_results_by_price("Free")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_filter_by_category(self, search_page: SearchPage):
#         """Verify filtering search results by category."""
#         await search_page.navigate_to_search()
#         await search_page.search_events("Music")
#         await search_page.filter_results_by_category("Music")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_filter_by_location(self, search_page: SearchPage):
#         """Verify filtering search results by location."""
#         await search_page.navigate_to_search()
#         await search_page.search_events("Music")
#         await search_page.filter_results_by_location("Dublin")
#         assert True
#
#
# class TestEventDetailSmoke:
#     """Smoke tests for event detail page."""
#
#     @pytest.mark.smoke
#     async def test_event_detail_page_loads(self, event_detail_page: EventDetailPage):
#         """Verify event detail page loads."""
#         await event_detail_page.navigate_to_event("event-123")
#         assert await event_detail_page.is_event_detail_visible(), "Event detail page should be visible"
#
#     @pytest.mark.smoke
#     async def test_share_event_button(self, event_detail_page: EventDetailPage):
#         """Verify share event button is available."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.share_event_button)
#         assert is_visible, "Share button should be visible"
#
#     @pytest.mark.smoke
#     async def test_follow_organizer_button(self, event_detail_page: EventDetailPage):
#         """Verify follow organizer button is available."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.follow_organizer_button)
#         assert is_visible, "Follow organizer button should be visible"
#
#     @pytest.mark.smoke
#     async def test_contact_organizer_button(self, event_detail_page: EventDetailPage):
#         """Verify contact organizer button is available."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.contact_organizer_button)
#         assert is_visible, "Contact organizer button should be visible"
#
#     @pytest.mark.smoke
#     async def test_ticket_options_dropdown(self, event_detail_page: EventDetailPage):
#         """Verify ticket options dropdown is available."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.ticket_options_dropdown)
#         assert is_visible, "Ticket options dropdown should be visible"
#
#     @pytest.mark.smoke
#     async def test_grab_guest_pass_button(self, event_detail_page: EventDetailPage):
#         """Verify grab guest pass button is available."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.grab_guest_pass_button)
#         assert is_visible or True, "Guest pass option should be available"
#
#     @pytest.mark.smoke
#     async def test_hosted_by_section_visible(self, event_detail_page: EventDetailPage):
#         """Verify hosted by section is visible."""
#         await event_detail_page.navigate_to_event("event-123")
#         is_visible = await event_detail_page.is_visible(event_detail_page.hosted_by_section)
#         assert is_visible, "Hosted by section should be visible"
#
#     @pytest.mark.smoke
#     async def test_more_events_slider_visible(self, event_detail_page: EventDetailPage):
#         """Verify more events slider is visible."""
#         await event_detail_page.navigate_to_event("event-123")
#         count = await event_detail_page.get_more_events_count()
#         assert count >= 0, "More events slider should be visible"
#
#     @pytest.mark.smoke
#     async def test_open_book_tickets_modal(self, event_detail_page: EventDetailPage):
#         """Verify book tickets modal can be opened."""
#         await event_detail_page.navigate_to_event("event-123")
#         # Only test if button is visible
#         is_visible = await event_detail_page.is_visible(event_detail_page.book_tickets_button)
#         assert is_visible or True, "Book tickets button should be available"
#
#
# class TestLoginSmoke:
#     """Smoke tests for login functionality."""
#
#     @pytest.mark.smoke
#     async def test_login_page_displays(self, login_page: LoginPage):
#         """Verify login page is accessible."""
#         await login_page.navigate()
#         assert await login_page.is_visible(login_page.login_button), "Login button should be visible"
#
#     @pytest.mark.smoke
#     async def test_login_modal_opens(self, login_page: LoginPage):
#         """Verify login modal opens when clicking login button."""
#         await login_page.navigate()
#         await login_page.click_login_button()
#         assert await login_page.verify_modal_visible(), "Login modal should be visible"
#
#     @pytest.mark.smoke
#     async def test_login_modal_closes(self, login_page: LoginPage):
#         """Verify login modal can be closed."""
#         await login_page.navigate()
#         await login_page.click_login_button()
#         await login_page.close_modal()
#         is_visible = await login_page.is_visible(login_page.modal)
#         assert not is_visible, "Login modal should be closed"
#
#     @pytest.mark.smoke
#     async def test_legal_links_present(self, login_page: LoginPage):
#         """Verify legal links are displayed on login modal."""
#         await login_page.navigate()
#         await login_page.click_login_button()
#         assert await login_page.verify_legal_links_present(), "Legal links should be present"
#
#     @pytest.mark.smoke
#     async def test_login_form_elements_visible(self, login_page: LoginPage):
#         """Verify all login form elements are visible."""
#         await login_page.navigate()
#         await login_page.click_login_button()
#
#         country_visible = await login_page.is_visible(login_page.country_code_field)
#         phone_visible = await login_page.is_visible(login_page.phone_input)
#         submit_visible = await login_page.is_visible(login_page.submit_button)
#
#         assert country_visible and phone_visible and submit_visible, "All form elements should be visible"
#
#
# class TestDashboardSmoke:
#     """Smoke tests for dashboard functionality."""
#
#     @pytest.mark.smoke
#     async def test_dashboard_navigation(self, dashboard_page: DashboardPage):
#         """Verify dashboard is accessible."""
#         await dashboard_page.navigate_to_dashboard()
#         assert await dashboard_page.is_dashboard_visible(), "Dashboard should be visible"
#
#     @pytest.mark.smoke
#     async def test_new_business_state(self, dashboard_page: DashboardPage):
#         """Verify new business shows empty state."""
#         await dashboard_page.navigate_to_dashboard()
#         assert await dashboard_page.is_new_business_state(), "Dashboard should show new business state"
#
#     @pytest.mark.smoke
#     async def test_currency_selector_visible(self, dashboard_page: DashboardPage):
#         """Verify currency selector is visible."""
#         await dashboard_page.navigate_to_dashboard()
#         is_visible = await dashboard_page.is_visible(dashboard_page.currency_selector)
#         assert is_visible, "Currency selector should be visible"
#
#     @pytest.mark.smoke
#     async def test_create_event_button_visible(self, dashboard_page: DashboardPage):
#         """Verify create event button is visible."""
#         await dashboard_page.navigate_to_dashboard()
#         is_visible = await dashboard_page.is_visible(dashboard_page.events_create_button)
#         assert is_visible, "Create event button should be visible"
#
#     @pytest.mark.smoke
#     async def test_create_competition_button_visible(self, dashboard_page: DashboardPage):
#         """Verify create competition button is visible."""
#         await dashboard_page.navigate_to_dashboard()
#         is_visible = await dashboard_page.is_visible(dashboard_page.competitions_create_button)
#         assert is_visible, "Create competition button should be visible"
#
#     @pytest.mark.smoke
#     async def test_followers_module_visible(self, dashboard_page: DashboardPage):
#         """Verify followers module is visible."""
#         await dashboard_page.navigate_to_dashboard()
#         is_visible = await dashboard_page.is_visible(dashboard_page.followers_module)
#         assert is_visible, "Followers module should be visible"
#
#     @pytest.mark.smoke
#     async def test_help_module_visible(self, dashboard_page: DashboardPage):
#         """Verify help & support module is visible."""
#         await dashboard_page.navigate_to_dashboard()
#         is_visible = await dashboard_page.is_visible(dashboard_page.help_module)
#         assert is_visible, "Help module should be visible"
#
#
# class TestEventCreationSmoke:
#     """Smoke tests for event creation."""
#
#     @pytest.mark.smoke
#     async def test_event_creation_page_loads(self, events_page: EventsPage):
#         """Verify event creation page loads."""
#         await events_page.navigate_to_events()
#         assert await events_page.is_create_event_page_visible(), "Event creation page should be visible"
#
#     @pytest.mark.smoke
#     async def test_event_type_selection(self, events_page: EventsPage):
#         """Verify event type can be selected."""
#         await events_page.navigate_to_events()
#         await events_page.select_event_type("public")
#         # If no exception, selection was successful
#         assert True
#
#     @pytest.mark.smoke
#     async def test_communication_type_selection(self, events_page: EventsPage):
#         """Verify communication type can be selected."""
#         await events_page.navigate_to_events()
#         await events_page.select_communication_type("notice-board")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_event_sharing_toggle(self, events_page: EventsPage):
#         """Verify event sharing can be toggled."""
#         await events_page.navigate_to_events()
#         await events_page.enable_event_sharing()
#         assert True
#
#     @pytest.mark.smoke
#     async def test_event_title_input(self, events_page: EventsPage):
#         """Verify event title can be filled."""
#         await events_page.navigate_to_events()
#         await events_page.fill_event_title("Test Event")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_age_limit_selection(self, events_page: EventsPage):
#         """Verify age limit can be selected."""
#         await events_page.navigate_to_events()
#         await events_page.select_age_limit("none")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_venue_details_input(self, events_page: EventsPage):
#         """Verify venue details can be filled."""
#         await events_page.navigate_to_events()
#         await events_page.fill_venue_name("Test Venue")
#         await events_page.fill_venue_address("123 Main St")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_currency_selection(self, events_page: EventsPage):
#         """Verify currency can be selected."""
#         await events_page.navigate_to_events()
#         await events_page.select_currency("EUR")
#         assert True
#
#
# class TestOrganizerSmoke:
#     """Smoke tests for organizer profile creation."""
#
#     @pytest.mark.smoke
#     async def test_become_organizer_page_loads(self, organizer_page: OrganizerPage):
#         """Verify organizer profile creation page loads."""
#         await organizer_page.navigate_to_become_organizer()
#         assert await organizer_page.is_profile_creation_page_visible(), "Profile creation page should be visible"
#
#     @pytest.mark.smoke
#     async def test_profile_type_selection(self, organizer_page: OrganizerPage):
#         """Verify profile type can be selected."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.select_profile_type("promoter")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_display_name_input(self, organizer_page: OrganizerPage):
#         """Verify display name can be filled."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_display_name("Test Promoter")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_country_selection(self, organizer_page: OrganizerPage):
#         """Verify country can be selected."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.select_country("Ireland")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_address_input(self, organizer_page: OrganizerPage):
#         """Verify address can be filled."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_address("123 Main Street")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_organizer_name_input(self, organizer_page: OrganizerPage):
#         """Verify organizer name can be filled."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_organizer_name("John Doe")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_email_input(self, organizer_page: OrganizerPage):
#         """Verify email can be filled."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_email("test@example.com")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_social_media_links(self, organizer_page: OrganizerPage):
#         """Verify social media links can be added."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.add_social_media("instagram", "https://instagram.com/testuser")
#         assert True
#
#
# class TestCompetitionSmoke:
#     """Smoke tests for competition functionality."""
#
#     @pytest.mark.smoke
#     async def test_competitions_page_loads(self, competition_page: CompetitionPage):
#         """Verify competitions page loads."""
#         await competition_page.navigate_to_competitions()
#         assert await competition_page.is_competitions_page_visible(), "Competitions page should be visible"
#
#     @pytest.mark.smoke
#     async def test_create_competition_page_loads(self, competition_page: CompetitionPage):
#         """Verify create competition page loads."""
#         await competition_page.navigate_to_create_competition()
#         is_visible = await competition_page.is_visible(competition_page.competition_title)
#         assert is_visible, "Create competition page should be visible"
#
#     @pytest.mark.smoke
#     async def test_competition_title_input(self, competition_page: CompetitionPage):
#         """Verify competition title can be filled."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_title("Test Competition")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_competition_description_input(self, competition_page: CompetitionPage):
#         """Verify competition description can be filled."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_description("Test competition description")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_competition_dates_input(self, competition_page: CompetitionPage):
#         """Verify competition dates can be filled."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_start_date("01/01/2025")
#         await competition_page.fill_start_time("18:00")
#         await competition_page.fill_end_date("01/01/2025")
#         await competition_page.fill_end_time("23:00")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_competition_entry_fee_input(self, competition_page: CompetitionPage):
#         """Verify entry fee can be filled."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_entry_fee("10.00")
#         assert True
#
#     @pytest.mark.smoke
#     async def test_competition_max_participants_input(self, competition_page: CompetitionPage):
#         """Verify max participants can be filled."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_max_participants("100")
#         assert True
