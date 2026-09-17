import time
import json
import pytest
from utils.config import COMPETITION_DATA_PATH
from utils.config import EVENT_COMPETITION_DATA_PATH
from pages.competitions_page import CompetitionsPage

#data for genneral competition
def load_competition_test_data():
    """Reads data using the path provided by config.py"""
    with open(COMPETITION_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)
#data for event competition
def load_event_competition_test_data():
    """Reads data using the path provided by config.py"""   
    with open(EVENT_COMPETITION_DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

class TestCompetitionsRegression:
    """Regression tests for Competitions functionality."""


    #--------------------------------------------------------------------------------------------------------------------

    #General competition function calls

    @pytest.mark.regression
    @pytest.mark.flaky(reruns=5, reruns_delay=2)
    @pytest.mark.parametrize("competition_data", [load_competition_test_data()])

    def test_create_general_competition(self, competitions_page: CompetitionsPage, competition_data: dict , business_logged_in_page):
        """Create a general competition using dynamic test data."""
        competitions_page.navigate_to_competitions()
        competitions_page.select_general_competition()
        competitions_page.select_region(competition_data["region"])
        competitions_page.upload_image(competition_data["image"])
        competitions_page.enter_title(competition_data["title"])
        competitions_page.enter_about_competition(competition_data["about"])
        competitions_page.enter_age_limit(competition_data["age_limit"])
        competitions_page.enter_winners_quantity( competition_data["winners_quantity"] )
        competitions_page.enter_contact_number(competition_data["contact_number"])
        competitions_page.click_next()
        competitions_page.accept_usage_guidance()
        competitions_page.enter_competition_terms(competition_data["terms"])
        competitions_page.click_next_terms()
        competitions_page.select_start_date(competition_data["start_date"])
        competitions_page.select_start_time(competition_data["start_time"])
        competitions_page.enter_campaign_length(competition_data["length"])
        competitions_page.click_next_duration()
        competitions_page.publish_competition()
        competitions_page.confirm_publish()
        competitions_page.close_published_message()
        competitions_page.skip_post_creation_setup()
        competitions_page.go_back()

        assert competitions_page.new_competition.is_visible(), (
            "The competitions page should be visible after returning "
            "from the published competition."
        )


        #----------------------------------------------------------------------------------------------

    @pytest.mark.regression
    @pytest.mark.parametrize( "competition_data", [load_event_competition_test_data()] )

# Event competition function calls

    def test_create_event_competition(
        self, competitions_page: CompetitionsPage, competition_data: dict, business_logged_in_page):
        """Create a competition linked to an existing event."""
        competitions_page.navigate_to_competitions()
        competitions_page.select_event_competition()
        competitions_page.link_event()
        competitions_page.search_event(competition_data["event_name"])
        competitions_page.select_event_checkbox()
        competitions_page.select_linked_event()
        competitions_page.upload_image(competition_data["image"])
        competitions_page.enter_title(competition_data["title"])
        competitions_page.enter_about_competition(competition_data["about"])
        competitions_page.enter_age_limit(competition_data["age_limit"])
        competitions_page.enter_winners_quantity( competition_data["winners_quantity"])
        competitions_page.enter_contact_number( competition_data["contact_number"] )
        competitions_page.click_next()
        competitions_page.accept_usage_guidance()
        competitions_page.enter_competition_terms(competition_data["terms"])
        competitions_page.click_next_terms()
        competitions_page.select_start_date(competition_data["start_date"])
        competitions_page.select_start_time(competition_data["start_time"])
        competitions_page.draw_dates(competition_data["draw_date"])
        competitions_page.select_draw_time(competition_data["draw_time"])
        competitions_page.click_next_duration()
        competitions_page.publish_competition()
        competitions_page.confirm_publish()
        competitions_page.close_published_message()
        competitions_page.skip_post_creation_setup()
        competitions_page.go_back()

        assert competitions_page.new_competition.is_visible(), (
            "The competitions page should be visible after returning "
            "from the published event competition."
        )

        

#--------------------------------------------------------------------------------------------------------------

# event attendee competition function calls


    @pytest.mark.regression
    @pytest.mark.parametrize( "competition_data", [load_event_competition_test_data()] )


    def test_create_event_attendee_competition(
        self, competitions_page: CompetitionsPage, competition_data: dict,business_logged_in_page):
        """Create a competition linked to an existing event."""
        competitions_page.navigate_to_competitions()
        competitions_page.select_event_attendee_competition()
        competitions_page.link_event()
        competitions_page.search_event(competition_data["event_name"])
        competitions_page.select_event_checkbox()
        competitions_page.select_linked_event()
        competitions_page.upload_image(competition_data["image"])
        competitions_page.enter_title(competition_data["title"])
        competitions_page.enter_about_competition(competition_data["about"])
        competitions_page.enter_age_limit(competition_data["age_limit"])
        competitions_page.enter_winners_quantity( competition_data["winners_quantity"])
        competitions_page.enter_contact_number( competition_data["contact_number"] )
        competitions_page.click_next()
        competitions_page.accept_usage_guidance()
        competitions_page.enter_competition_terms(competition_data["terms"])
        competitions_page.click_next_terms()
        competitions_page.select_start_date(competition_data["start_date"])
        competitions_page.select_start_time(competition_data["start_time"])
        competitions_page.draw_dates(competition_data["draw_date"])
        competitions_page.select_draw_time(competition_data["draw_time"])
        competitions_page.click_next_duration()
        competitions_page.publish_competition()
        competitions_page.confirm_publish()
        competitions_page.close_published_message()
        competitions_page.skip_post_creation_setup()
        competitions_page.go_back()

        assert competitions_page.new_competition.is_visible(), (
            "The competitions page should be visible after returning "
            "from the published event competition."
        )
