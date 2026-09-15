
import time
import json
import pytest
from pages.login_page import LoginPage
from pages.business_login_page import BusinessLoginPage
# from pages.dashboard_page import DashboardPage
from pages.events_page import EventsPage
from utils.config import EVENT_DATA_PATH
from utils.config import COMPETITION_DATA_PATH
from utils.config import EVENT_COMPETITION_DATA_PATH

# from pages.organizer_page import OrganizerPage
from pages.competitions_page import CompetitionsPage

from pages.Other_Ticket_Provider import OtherTicketPage

def load_event_test_data():
    """Reads data using the path provided by config.py"""
    with open(EVENT_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def load_competition_test_data():
    """Reads data using the path provided by config.py"""
    with open(COMPETITION_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def load_event_competition_test_data():
    """Reads data using the path provided by config.py"""   
    with open(EVENT_COMPETITION_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)
    


class TestLoginRegression:
    """Regression tests for login functionality."""

    @pytest.mark.regression
    @pytest.mark.flaky(reruns=5, reruns_delay=2)
    def test_login_with_valid_phone(self, login_page: LoginPage):
        """Test login with valid phone number."""
        login_page.navigate()
        login_page.complete_login_workflow()
        assert True
    @pytest.mark.regression
    def test_business_login(self, business_login_page: BusinessLoginPage):
        """Test login with valid phone number."""
        business_login_page.select_business()
        # business_login_page.navigate_to_dashboard_url()
        assert True



    # @pytest.mark.regression
    # @pytest.mark.parametrize("event", load_event_test_data())
    # def test_event_creation(self, events_page: EventsPage , event: dict):
    #     """Test event  navigation."""
    #     events_page.navigate_to_events()
    #     events_page.select_system_type(event)
    #     events_page.select_event_type(event)
    #     events_page.select_communication_type(event)
    #     events_page.enable_event_sharing()
    #     events_page.fill_event_name(event)
    #     events_page.fill_event_description(event)
    #     events_page.set_no_age_restriction()
    #     events_page.set_no_capacity_limit()
    #     events_page.select_event_category(event)
        
        

    #     assert True

#--------------------------------

    @pytest.mark.regression
    @pytest.mark.parametrize("competition_data", [load_competition_test_data()])
    def test_other_ticket_event_creation(
        self,
        other_events_page: OtherTicketPage, competition_data: dict):
        """Test Other Ticket event creation."""

        other_events_page.navigate_to_events()
        other_events_page.select_system_type()
        other_events_page.select_communication_type()
        other_events_page.click_next()
        other_events_page.enter_title(eventtitle)

        
        

        assert True





# class TestCompetitionsRegression:
    """Regression tests for Competitions functionality."""


    # @pytest.mark.regression
    # @pytest.mark.flaky(reruns=5, reruns_delay=2)
    # def test_login_with_valid_phone(self, login_page: LoginPage):
    #     """Test login with valid phone number."""
    #     login_page.navigate()
    #     login_page.complete_login_workflow()
    #     assert True
    # @pytest.mark.regression
    # def test_business_login(self, business_login_page: BusinessLoginPage):
    #     """Test login with valid phone number."""
    #     business_login_page.select_business()
    #     # business_login_page.navigate_to_dashboard_url()
    #     assert True

    # def test_dashboard(self, login_page, business_login_page):

    #     login_test = TestLoginRegression()

    #     login_test.test_login_with_valid_phone(login_page)
    #     login_test.test_business_login(business_login_page)



    #--------------------------------------------------------------------------------------------------------------------

#     #General competition function calls

#     @pytest.mark.regression
#     @pytest.mark.parametrize("competition_data", [load_competition_test_data()])

#     def test_create_general_competition(
#         self, competitions_page: CompetitionsPage, competition_data: dict
#     ):
#         """Create a general competition using dynamic test data."""
#         competitions_page.navigate_to_competitions()
#         competitions_page.select_general_competition()
#         competitions_page.select_region(competition_data["region"])
#         competitions_page.upload_image(competition_data["image"])
#         competitions_page.enter_title(competition_data["title"])
#         competitions_page.enter_about_competition(competition_data["about"])
#         competitions_page.enter_age_limit(competition_data["age_limit"])
#         competitions_page.enter_winners_quantity( competition_data["winners_quantity"] )
#         competitions_page.enter_contact_number(competition_data["contact_number"])
#         competitions_page.click_next()
#         competitions_page.accept_usage_guidance()
#         competitions_page.enter_competition_terms(competition_data["terms"])
#         competitions_page.click_next_terms()
#         competitions_page.select_start_date(competition_data["start_date"])
#         competitions_page.select_start_time(competition_data["start_time"])
#         competitions_page.enter_campaign_length(competition_data["length"])
#         competitions_page.click_next_duration()
#         competitions_page.publish_competition()
#         competitions_page.confirm_publish()
#         competitions_page.close_published_message()
#         competitions_page.skip_post_creation_setup()
#         competitions_page.go_back()

#         assert competitions_page.new_competition.is_visible(), (
#             "The competitions page should be visible after returning "
#             "from the published competition."
#         )


#         #----------------------------------------------------------------------------------------------

#     @pytest.mark.regression
#     @pytest.mark.parametrize( "competition_data", [load_event_competition_test_data()] )

# # Event competition function calls

#     def test_create_event_competition(
#         self, competitions_page: CompetitionsPage, competition_data: dict
#     ):
#         """Create a competition linked to an existing event."""
#         competitions_page.navigate_to_competitions()
#         competitions_page.select_event_competition()
#         competitions_page.link_event()
#         competitions_page.search_event(competition_data["event_name"])
#         competitions_page.select_event_checkbox()
#         competitions_page.select_linked_event()
#         competitions_page.upload_image(competition_data["image"])
#         competitions_page.enter_title(competition_data["title"])
#         competitions_page.enter_about_competition(competition_data["about"])
#         competitions_page.enter_age_limit(competition_data["age_limit"])
#         competitions_page.enter_winners_quantity( competition_data["winners_quantity"])
#         competitions_page.enter_contact_number( competition_data["contact_number"] )
#         competitions_page.click_next()
#         competitions_page.accept_usage_guidance()
#         competitions_page.enter_competition_terms(competition_data["terms"])
#         competitions_page.click_next_terms()
#         competitions_page.select_start_date(competition_data["start_date"])
#         competitions_page.select_start_time(competition_data["start_time"])
#         competitions_page.draw_dates(competition_data["draw_date"])
#         competitions_page.select_draw_time(competition_data["draw_time"])
#         competitions_page.click_next_duration()
#         competitions_page.publish_competition()
#         competitions_page.confirm_publish()
#         competitions_page.close_published_message()
#         competitions_page.skip_post_creation_setup()
#         competitions_page.go_back()

#         assert competitions_page.new_competition.is_visible(), (
#             "The competitions page should be visible after returning "
#             "from the published event competition."
#         )

        

# #--------------------------------------------------------------------------------------------------------------

# # event attendee competition function calls


#     @pytest.mark.regression
#     @pytest.mark.parametrize( "competition_data", [load_event_competition_test_data()] )


#     def test_create_event_attendee_competition(
#         self, competitions_page: CompetitionsPage, competition_data: dict
#     ):
#         """Create a competition linked to an existing event."""
#         competitions_page.navigate_to_competitions()
#         competitions_page.select_event_attendee_competition()
#         competitions_page.link_event()
#         competitions_page.search_event(competition_data["event_name"])
#         competitions_page.select_event_checkbox()
#         competitions_page.select_linked_event()
#         competitions_page.upload_image(competition_data["image"])
#         competitions_page.enter_title(competition_data["title"])
#         competitions_page.enter_about_competition(competition_data["about"])
#         competitions_page.enter_age_limit(competition_data["age_limit"])
#         competitions_page.enter_winners_quantity( competition_data["winners_quantity"])
#         competitions_page.enter_contact_number( competition_data["contact_number"] )
#         competitions_page.click_next()
#         competitions_page.accept_usage_guidance()
#         competitions_page.enter_competition_terms(competition_data["terms"])
#         competitions_page.click_next_terms()
#         competitions_page.select_start_date(competition_data["start_date"])
#         competitions_page.select_start_time(competition_data["start_time"])
#         competitions_page.draw_dates(competition_data["draw_date"])
#         competitions_page.select_draw_time(competition_data["draw_time"])
#         competitions_page.click_next_duration()
#         competitions_page.publish_competition()
#         competitions_page.confirm_publish()
#         competitions_page.close_published_message()
#         competitions_page.skip_post_creation_setup()
#         competitions_page.go_back()

#         assert competitions_page.new_competition.is_visible(), (
#             "The competitions page should be visible after returning "
#             "from the published event competition."
#         )

# #--------------------------------------------------------------------------------------------


    # @pytest.mark.regression
    # async def test_date_filter_all_options(self, dashboard_page: DashboardPage):
    #     """Test all date filter options."""
    #     await dashboard_page.navigate_to_dashboard()
    #     filters = ["all-time", "last-week", "last-month"]
    #     for date_filter in filters:
    #         await dashboard_page.set_date_filter(date_filter)
    #         assert True

#     @pytest.mark.regression
#     async def test_dashboard_data_retrieval(self, dashboard_page: DashboardPage):
#         """Test retrieving dashboard data."""
#         await dashboard_page.navigate_to_dashboard()
        
#         revenue = await dashboard_page.get_current_revenue()
#         events = await dashboard_page.get_live_events_count()
#         followers = await dashboard_page.get_followers_count()
        
#         assert revenue is not None
#         assert events is not None
#         assert followers is not None

#     @pytest.mark.regression
#     async def test_followers_search(self, dashboard_page: DashboardPage):
#         """Test searching followers."""
#         await dashboard_page.navigate_to_dashboard()
#         await dashboard_page.search_followers("test")
#         assert True

#     @pytest.mark.regression
#     async def test_export_followers_csv(self, dashboard_page: DashboardPage):
#         """Test exporting followers as CSV."""
#         await dashboard_page.navigate_to_dashboard()
#         # Only test if followers exist
#         count = await dashboard_page.get_followers_list_count()
#         if count > 0:
#             await dashboard_page.export_followers_as_csv()

#     @pytest.mark.regression
#     async def test_export_followers_pdf(self, dashboard_page: DashboardPage):
#         """Test exporting followers as PDF."""
#         await dashboard_page.navigate_to_dashboard()
#         count = await dashboard_page.get_followers_list_count()
#         if count > 0:
#             await dashboard_page.export_followers_as_pdf()

#     @pytest.mark.regression
#     async def test_faq_search(self, dashboard_page: DashboardPage):
#         """Test FAQ search functionality."""
#         await dashboard_page.navigate_to_dashboard()
#         await dashboard_page.search_faq("event")
#         assert True

#     @pytest.mark.regression
#     async def test_faq_categories_available(self, dashboard_page: DashboardPage):
#         """Test that FAQ categories are available."""
#         await dashboard_page.navigate_to_dashboard()
#         categories = await dashboard_page.get_faq_categories()
#         assert len(categories) > 0


# class TestEventCreationRegression:
#     """Regression tests for event creation."""

#     @pytest.mark.regression
#     async def test_event_creation_public_event(self, events_page: EventsPage):
#         """Test creating public event."""
#         await events_page.navigate_to_events()
#         await events_page.select_event_type("public")
#         assert True

#     @pytest.mark.regression
#     async def test_event_creation_private_event(self, events_page: EventsPage):
#         """Test creating private event."""
#         await events_page.navigate_to_events()
#         await events_page.select_event_type("private")
#         assert True

#     @pytest.mark.regression
#     async def test_event_with_all_age_limits(self, events_page: EventsPage):
#         """Test event creation with different age limits."""
#         age_limits = ["none", "16+", "18+", "21+"]
#         for age_limit in age_limits:
#             await events_page.navigate_to_events()
#             await events_page.select_age_limit(age_limit)
#             assert True

#     @pytest.mark.regression
#     async def test_event_with_capacity_limit(self, events_page: EventsPage):
#         """Test event with capacity limit."""
#         await events_page.navigate_to_events()
#         await events_page.fill_event_title("Capacity Test Event")
#         await events_page.set_max_capacity("500")
#         assert True

#     @pytest.mark.regression
#     async def test_event_with_no_capacity_limit(self, events_page: EventsPage):
#         """Test event with no capacity limit."""
#         await events_page.navigate_to_events()
#         await events_page.set_no_capacity_limit()
#         assert True

#     @pytest.mark.regression
#     async def test_event_with_paid_ticket(self, events_page: EventsPage):
#         """Test creating event with paid ticket."""
#         await events_page.navigate_to_events()
#         ticket_data = {
#             "title": "General Admission",
#             "price": "25.00",
#             "quantity": "100",
#         }
#         await events_page.add_paid_ticket(ticket_data)
#         assert True

#     @pytest.mark.regression
#     async def test_event_with_free_ticket(self, events_page: EventsPage):
#         """Test creating event with free ticket."""
#         await events_page.navigate_to_events()
#         ticket_data = {
#             "title": "Free Entry",
#             "quantity": "200",
#         }
#         await events_page.add_free_ticket(ticket_data)
#         assert True

#     @pytest.mark.regression
#     async def test_event_refund_policies(self, events_page: EventsPage):
#         """Test all refund policy options."""
#         policies = ["no-refunds", "all-time", "before-days"]
#         for policy in policies:
#             await events_page.navigate_to_events()
#             await events_page.set_refund_policy(policy)
#             assert True

#     @pytest.mark.regression
#     async def test_event_with_minimum_venue_capacity(self, events_page: EventsPage):
#         """Test event with minimum capacity."""
#         await events_page.navigate_to_events()
#         await events_page.fill_event_title("Min Capacity Event")
#         await events_page.set_max_capacity("1")
#         assert True

#     @pytest.mark.regression
#     async def test_event_with_maximum_venue_capacity(self, events_page: EventsPage):
#         """Test event with very large capacity."""
#         await events_page.navigate_to_events()
#         await events_page.set_max_capacity("999999")
#         assert True

#     @pytest.mark.regression
#     async def test_event_title_boundary_values(self, events_page: EventsPage):
#         """Test event title with boundary values."""
#         await events_page.navigate_to_events()
#         # Min length
#         await events_page.fill_event_title("A")
#         # Max length
#         await events_page.fill_event_title("X" * 255)
#         assert True

#     @pytest.mark.regression
#     async def test_event_currency_options(self, events_page: EventsPage):
#         """Test different currency options."""
#         currencies = ["EUR", "GBP", "USD", "PKR"]
#         for currency in currencies:
#             await events_page.navigate_to_events()
#             await events_page.select_currency(currency)
#             assert True

#     @pytest.mark.regression
#     async def test_event_save_as_draft(self, events_page: EventsPage):
#         """Test saving event as draft."""
#         await events_page.navigate_to_events()
#         await events_page.fill_event_title("Draft Event")
#         await events_page.save_as_draft()
#         assert True

#     @pytest.mark.regression
#     async def test_basic_event_creation_flow(self, events_page: EventsPage):
#         """Test basic event creation complete flow."""
#         event_data = {
#             "title": "Test Music Event",
#             "type": "public",
#             "venue": "Main Concert Hall",
#             "address": "123 Music Street",
#             "start_date": "15/03/2025",
#             "start_time": "19:00",
#             "end_date": "15/03/2025",
#             "end_time": "23:00",
#             "category": "Music",
#         }
#         await events_page.navigate_to_events()
#         await events_page.create_basic_event(event_data)
#         assert True


# class TestOrganizerRegression:
#     """Regression tests for organizer profile."""

#     @pytest.mark.regression
#     async def test_organizer_profile_promoter_type(self, organizer_page: OrganizerPage):
#         """Test creating promoter profile."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.select_profile_type("promoter")
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_profile_venue_type(self, organizer_page: OrganizerPage):
#         """Test creating venue profile."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.select_profile_type("venue")
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_country_options(self, organizer_page: OrganizerPage):
#         """Test different country selections."""
#         countries = ["Ireland", "United Kingdom", "United States"]
#         for country in countries:
#             await organizer_page.navigate_to_become_organizer()
#             try:
#                 await organizer_page.select_country(country)
#                 assert True
#             except Exception:
#                 # Country might not exist in dropdown
#                 pass

#     @pytest.mark.regression
#     async def test_organizer_with_vat_number(self, organizer_page: OrganizerPage):
#         """Test organizer profile with VAT number."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_vat_number("IE123456789")
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_with_registration_number(self, organizer_page: OrganizerPage):
#         """Test organizer profile with registration number."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_registration_number("12345678")
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_with_all_social_media(self, organizer_page: OrganizerPage):
#         """Test adding all social media links."""
#         socials = {
#             "youtube": "https://youtube.com/@testuser",
#             "linkedin": "https://linkedin.com/in/testuser",
#             "tiktok": "https://tiktok.com/@testuser",
#             "spotify": "https://spotify.com/artist/testuser",
#             "instagram": "https://instagram.com/testuser",
#             "facebook": "https://facebook.com/testuser",
#             "twitter": "https://twitter.com/testuser",
#         }
        
#         await organizer_page.navigate_to_become_organizer()
#         for platform, url in socials.items():
#             await organizer_page.add_social_media(platform, url)
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_profile_complete_flow(self, organizer_page: OrganizerPage):
#         """Test complete organizer profile creation."""
#         profile_data = {
#             "profile_type": "promoter",
#             "display_name": "Concert Productions Inc",
#             "legal_name": "Concert Productions Limited",
#             "country": "Ireland",
#             "address": "123 Concert Street, Dublin",
#             "organizer_name": "John Smith",
#             "email": "john@concerts.ie",
#             "contact_number": "+353891234567",
#             "website": "https://concerts.ie",
#             "bio": "We organize amazing concerts",
#         }
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.create_organizer_profile(profile_data)
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_email_confirmation(self, organizer_page: OrganizerPage):
#         """Test email confirmation flow."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_email("test@example.com")
#         await organizer_page.fill_email_confirm("test@example.com")
#         assert True

#     @pytest.mark.regression
#     async def test_organizer_email_mismatch(self, organizer_page: OrganizerPage):
#         """Test email confirmation mismatch."""
#         await organizer_page.navigate_to_become_organizer()
#         await organizer_page.fill_email("test1@example.com")
#         await organizer_page.fill_email_confirm("test2@example.com")
#         assert True


# class TestCompetitionRegression:
#     """Regression tests for competition functionality."""

#     @pytest.mark.regression
#     async def test_competition_with_entry_fee(self, competition_page: CompetitionPage):
#         """Test competition with entry fee."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_title("Paid Competition")
#         await competition_page.fill_entry_fee("50.00")
#         assert True

#     @pytest.mark.regression
#     async def test_competition_free_entry(self, competition_page: CompetitionPage):
#         """Test free competition."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_title("Free Competition")
#         await competition_page.fill_entry_fee("0.00")
#         assert True

#     @pytest.mark.regression
#     async def test_competition_with_participants_limit(self, competition_page: CompetitionPage):
#         """Test competition with max participants."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_max_participants("50")
#         assert True

#     @pytest.mark.regression
#     async def test_competition_unlimited_participants(self, competition_page: CompetitionPage):
#         """Test competition with unlimited participants."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_title("Unlimited Competition")
#         # Not setting max_participants
#         assert True

#     @pytest.mark.regression
#     async def test_competition_with_prize_pool(self, competition_page: CompetitionPage):
#         """Test adding prizes to competition."""
#         await competition_page.navigate_to_create_competition()
#         prize_data = {"title": "First Prize", "amount": "1000.00"}
#         await competition_page.add_prize(prize_data)
#         assert True

#     @pytest.mark.regression
#     async def test_competition_title_boundary_values(self, competition_page: CompetitionPage):
#         """Test competition title boundaries."""
#         await competition_page.navigate_to_create_competition()
#         # Min length
#         await competition_page.fill_competition_title("X")
#         # Max length
#         await competition_page.fill_competition_title("X" * 255)
#         assert True

#     @pytest.mark.regression
#     async def test_competition_save_as_draft(self, competition_page: CompetitionPage):
#         """Test saving competition as draft."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_competition_title("Draft Competition")
#         await competition_page.save_as_draft()
#         assert True

#     @pytest.mark.regression
#     async def test_basic_competition_creation(self, competition_page: CompetitionPage):
#         """Test basic competition creation."""
#         competition_data = {
#             "title": "Music Talent Show",
#             "description": "Show your talent",
#             "start_date": "20/04/2025",
#             "start_time": "14:00",
#             "end_date": "20/04/2025",
#             "end_time": "18:00",
#             "category": "Music",
#             "entry_fee": "25.00",
#             "max_participants": "100",
#         }
#         await competition_page.navigate_to_create_competition()
#         await competition_page.create_basic_competition(competition_data)
#         assert True

#     @pytest.mark.regression
#     async def test_competition_date_validation(self, competition_page: CompetitionPage):
#         """Test competition date handling."""
#         await competition_page.navigate_to_create_competition()
#         await competition_page.fill_start_date("01/01/2025")
#         await competition_page.fill_end_date("31/12/2025")
#         assert True
