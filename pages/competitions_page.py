#  """Page object for creating and managing competitions."""

from pathlib import Path
import json
import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.config import BASE_URL, EVENT_COMPETITION_DATA_PATH
from utils.config import API_URL


class CompetitionsPage(BasePage):
    """General competition creation workflow."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.competitions_menu = page.get_by_role("option", name="Competitions")


      #General competition creation workflow locators

        self.new_competition = page.get_by_test_id("create-competition-btn")
        self.general_competion = page.get_by_test_id("select-general-competition-card").get_by_text("All Orgonize users are")
        self.continue_button = page.get_by_role("button", name="Continue")


        self.region_dropdown = page.get_by_test_id("region-dropdown")
        self.region_option = page.get_by_test_id("region-option")


        self.browse_image = page.get_by_test_id("media-picker-browse-btn")
        self.save_image = page.get_by_role("button", name="Save Image")

        self.flagged_image_text = page.get_by_text("Image flagged: Violence")

        
        self.title_input = page.get_by_test_id("competition-title-input")
        self.about_input = page.get_by_role("textbox", name="Editor editing area: main.")


        self.age_limit_input = page.get_by_role("spinbutton", name="Years")
        self.winners_quantity_input = page.get_by_test_id("winner-quantity-input")
        self.contact_number_input = page.get_by_test_id("phone-number-input")

        
        self.terms_editor = page.get_by_role("textbox", name="Editor editing area: main.")
        
        self.usage_guidance_checkbox = page.get_by_test_id("agree-terms-checkbox")
        self.terms_next_button = page.get_by_test_id("competition-terms-next-update-btn")

        self.start_date = page.get_by_test_id("competition-start-date-input")
        self.start_time = page.get_by_test_id("competition-start-time-input")

        self.campaign_length = page.get_by_test_id("competition-campaign-length-input")

        self.duration_next_button = page.get_by_test_id("competition-duration-next-update-btn")

        self.next_button = page.get_by_test_id("competition-next-update-btn")


        self.publish_button = page.get_by_test_id("competition-publish-btn")

        self.confirm_publish_button = page.get_by_test_id("confirm-competition-publish-btn")

        self.created_message = page.get_by_text("Competition Created Successfully", exact=True)

        self.published_close_button = page.get_by_test_id("competition-published-close-btn")

        self.skip_button = page.get_by_role("button", name="Skip for Now")

        self.back_button = page.get_by_role("img", name="back")


#event completion creation workflow locators

        self.event_competition_card = page.get_by_test_id("select-event-competition-card")
        self.event_continue_button = page.get_by_test_id("continue-competition-type-btn")


        self.link_event_button = page.get_by_test_id("link-event-btn")
        self.search_input = page.get_by_test_id("search-input")

        self.event_checkbox = page.locator(".custom-checkbox > label")
        self.select_linked_event_button = page.get_by_test_id("select-linked-event-btn")

        self.draw_date = page.get_by_test_id("competition-draw-date-toggle")
        self.draw_time_clock_icon = page.get_by_test_id("competition-draw-time-clock-icon")

        self.link_event_record = page.get_by_test_id("link-event-record")


# Event competition creation workflow methods

        self.event_attendee_competition_card = page.get_by_test_id("select-event-attendee-competition-card")
#---------------------------------------------------------------------------------------------------------------------------------

        #General competition creation workflow methods

    def navigate_to_competitions(self) -> None:
        """Open the competitions page."""
        expect(self.competitions_menu).to_be_visible(timeout=2000)
        expect(self.competitions_menu).to_be_enabled()
        self.competitions_menu.click()    
        expect(self.new_competition).to_be_visible(timeout=2000)
        expect(self.new_competition).to_be_enabled()

    def select_general_competition(self) -> None:
        """Open the general competition creation form."""
        self.new_competition.click()
        expect(self.general_competion).to_be_visible(timeout=2000)
        self.general_competion.click()
        expect(self.continue_button).to_be_enabled()
        self.continue_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def select_region(self, region: str) -> None:
        """Select a region from the region dropdown."""
        self.region_dropdown.click()
        region_option = self.page.get_by_text(region, exact=True)
        expect(region_option).to_be_visible(timeout=2000)
        region_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def upload_image(self, image_path: str) -> None:
        """Upload and save a competition image."""
        file_input = self.page.locator('input[type="file"]')
        expect(file_input).to_be_attached()

        image_file = Path(image_path)
        if not image_file.is_absolute():
            image_file = Path(__file__).resolve().parent.parent / image_file

        if not image_file.is_file():
            raise FileNotFoundError(f"Competition image not found: {image_file}")

        file_input.set_input_files(str(image_file))
        expect(self.flagged_image_text).not_to_be_visible(timeout=2000)
        expect(self.save_image).to_be_enabled()
        self.save_image.click()
        self.page.wait_for_timeout(11000)  # Wait for the region selection to be processed


    def enter_title(self, title: str) -> None:
        """Enter the competition title."""
        self.title_input.scroll_into_view_if_needed()
        self.title_input.fill(title)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def enter_about_competition(self, about: str) -> None:
        """Enter the competition description/about text."""
        self.about_input.scroll_into_view_if_needed()
        self.about_input.fill(about)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_age_limit(self, age_limit: str) -> None:
        """Enter the minimum age limit."""
        self.age_limit_input.scroll_into_view_if_needed()
        self.age_limit_input.fill(age_limit)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def enter_winners_quantity(self, winners_quantity: str) -> None:
        """Enter the number of winners."""
        self.winners_quantity_input.scroll_into_view_if_needed()
        self.winners_quantity_input.fill(winners_quantity)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def enter_contact_number(self, contact_number: str) -> None:
        """Enter the competition contact number."""
        self.contact_number_input.scroll_into_view_if_needed()
        self.contact_number_input.fill(contact_number)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def click_next(self) -> None:
        """Advance to the next creation step."""
        self.next_button.scroll_into_view_if_needed()

        expect(self.next_button).to_be_enabled(timeout=2000)
        self.next_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def accept_usage_guidance(self) -> None:
        """Accept the usage guidance checkbox."""
        self.usage_guidance_checkbox.scroll_into_view_if_needed()
        expect(self.usage_guidance_checkbox).to_be_enabled(timeout=2000)
        self.usage_guidance_checkbox.check()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_competition_terms(self, terms: str) -> None:
        """Enter the competition terms."""
        self.terms_editor.scroll_into_view_if_needed()
        expect(self.terms_editor).to_be_enabled(timeout=2000)
        self.terms_editor.fill(terms)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def click_next_terms(self) -> None:
        """Advance to the next step after entering terms."""
        self.terms_next_button.scroll_into_view_if_needed()
        expect(self.terms_next_button).to_be_enabled(timeout=2000)
        self.terms_next_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_start_date(self, date: str) -> None:
        """Select the competition start date."""
        self.start_date.click()
        date_option = self.page.get_by_text(date, exact=True)
        expect(date_option).to_be_visible()
        date_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_start_time(self, start_time: str) -> None:
        """Select the competition start time."""
        self.start_time.click()
        time_option = self.page.get_by_text(start_time, exact=True)
        expect(time_option).to_be_visible()
        time_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_campaign_length(self, length: str) -> None:
        """Enter the competition campaign length."""
        self.campaign_length.scroll_into_view_if_needed()
        expect(self.campaign_length).to_be_enabled(timeout=2000)
        self.campaign_length.fill(length)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    def click_next_duration(self) -> None:
        """Advance to the next step after selecting duration."""
        self.duration_next_button.scroll_into_view_if_needed()
        expect(self.duration_next_button).to_be_enabled(timeout=2000)
        self.duration_next_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def publish_competition(self) -> None:
        """Publish the competition."""
        self.publish_button.scroll_into_view_if_needed()
        expect(self.publish_button).to_be_enabled(timeout=2000)
        self.publish_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def confirm_publish(self) -> None:
        """Confirm the competition publication."""
        self.confirm_publish_button.scroll_into_view_if_needed()
        expect(self.confirm_publish_button).to_be_enabled(timeout=2000)
        self.confirm_publish_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

  

    def close_published_message(self) -> None:
        """Close the competition published confirmation message."""
        expect(self.published_close_button).to_be_visible(timeout=2000)
        expect(self.published_close_button).to_be_enabled(timeout=2000)
        self.published_close_button.click()
        self.page.wait_for_timeout(3000)# Wait for the region selection to be processed


    def skip_post_creation_setup(self) -> None:
        """Skip optional post-creation setup when displayed."""
        expect(self.skip_button).to_be_visible(timeout=2000)
        expect(self.skip_button).to_be_enabled(timeout=2000)
        self.skip_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def go_back(self) -> None:
        """Return from the competition completion screen."""
        expect(self.back_button).to_be_visible(timeout=2000)
        expect(self.back_button).to_be_enabled(timeout=2000)
        self.back_button.click()
    
        self.page.wait_for_timeout( 10000)  # Wait for the region selection to be processed

        


#--------------------------------------------------------------------------------------------------------------------------

# event completion creation workflow methods


   
   
    def select_event_competition(self) -> None:
        """Open the event competition creation form."""
        self.new_competition.click()
        expect(self.event_competition_card).to_be_visible(timeout=2000)
        self.event_competition_card.click()
        expect(self.event_continue_button).to_be_enabled()
        self.event_continue_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def search_event(self, event_name: str) -> None:
        """Search for an event by name."""
        self.search_input.scroll_into_view_if_needed()
        expect(self.search_input).to_be_enabled(timeout=2000)
        self.search_input.fill(event_name)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def link_event(self) -> None:
        """Link an event to the competition."""
        expect(self.link_event_button).to_be_visible(timeout=2000)
        expect(self.link_event_button).to_be_enabled(timeout=2000)
        self.link_event_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_event_checkbox(self) -> None:
        """Select the event checkbox."""
        expect(self.event_checkbox).to_be_visible(timeout=2000)
        expect(self.event_checkbox).to_be_enabled(timeout=2000)
        self.event_checkbox.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_linked_event(self) -> None:
        """Select the linked event."""
        expect(self.select_linked_event_button).to_be_visible(timeout=2000)
        expect(self.select_linked_event_button).to_be_enabled(timeout=2000)
        self.select_linked_event_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    
    
    def upload_image(self, image_path: str) -> None:
        """Upload and save a competition image."""
        file_input = self.page.locator('input[type="file"]')
        expect(file_input).to_be_attached()

        image_file = Path(image_path)
        if not image_file.is_absolute():
            image_file = Path(__file__).resolve().parent.parent / image_file

        if not image_file.is_file():
            raise FileNotFoundError(f"Competition image not found: {image_file}")

        file_input.set_input_files(str(image_file))
        expect(self.flagged_image_text).not_to_be_visible(timeout=2000)
        expect(self.save_image).to_be_enabled()
        self.save_image.click()
        self.page.wait_for_timeout(11000)  # Wait for the region selection to be processed

    def enter_title(self, title: str) -> None:
        """Enter the competition title."""
        self.title_input.scroll_into_view_if_needed()
        self.title_input.fill(title)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_about_competition(self, about: str) -> None:
        """Enter the competition description/about text."""
        self.about_input.scroll_into_view_if_needed()
        self.about_input.fill(about)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_age_limit(self, age_limit: str) -> None:  
        """Enter the minimum age limit."""
        self.age_limit_input.scroll_into_view_if_needed()
        self.age_limit_input.fill(age_limit)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_winners_quantity(self, winners_quantity: str) -> None:
        """Enter the number of winners."""
        self.winners_quantity_input.scroll_into_view_if_needed()
        self.winners_quantity_input.fill(winners_quantity)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_contact_number(self, contact_number: str) -> None:
        """Enter the competition contact number."""
        self.contact_number_input.scroll_into_view_if_needed()
        self.contact_number_input.fill(contact_number)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def click_next(self) -> None:
        """Advance to the next creation step."""
        self.next_button.scroll_into_view_if_needed()
        expect(self.next_button).to_be_enabled(timeout=2000)
        self.next_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def accept_usage_guidance(self) -> None:
        """Accept the usage guidance checkbox."""
        self.usage_guidance_checkbox.scroll_into_view_if_needed()
        expect(self.usage_guidance_checkbox).to_be_enabled(timeout=2000)
        self.usage_guidance_checkbox.check()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def enter_competition_terms(self, terms: str) -> None:
        """Enter the competition terms."""
        self.terms_editor.scroll_into_view_if_needed()
        expect(self.terms_editor).to_be_enabled(timeout=2000)
        self.terms_editor.fill(terms)
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def click_next_terms(self) -> None:
        """Advance to the next step after entering terms."""
        self.terms_next_button.scroll_into_view_if_needed()
        expect(self.terms_next_button).to_be_enabled(timeout=2000)
        self.terms_next_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_start_date(self, date: str) -> None:
        """Select the competition start date."""
        self.start_date.click()
        date_option = self.page.get_by_text(date, exact=True)
        expect(date_option).to_be_visible()
        date_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_start_time(self, start_time: str) -> None:
        """Select the competition start time."""
        self.start_time.click()
        time_option = self.page.get_by_text(start_time, exact=True)
        expect(time_option).to_be_visible()
        time_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def draw_dates(self, draw_date: str) -> None:
        """Select the competition draw date."""
        self.draw_date.click()
        date_option = self.page.get_by_text(draw_date, exact=True)
        expect(date_option).to_be_visible()
        date_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def select_draw_time(self, draw_time: str) -> None:
        """Select the competition draw time."""
        self.draw_time_clock_icon.click()
        time_option = self.page.get_by_text(draw_time, exact=True)
        expect(time_option).to_be_visible()
        time_option.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed


    
    def click_next_duration(self) -> None:
        """Advance to the next step after selecting duration."""
        self.duration_next_button.scroll_into_view_if_needed()
        expect(self.duration_next_button).to_be_enabled(timeout=2000)
        self.duration_next_button.click()
        self.page.wait_for_timeout(1500)

    def publish_competition(self) -> None:
        """Publish the competition."""
        self.publish_button.scroll_into_view_if_needed()
        expect(self.publish_button).to_be_enabled(timeout=2000)
        self.publish_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def confirm_publish(self) -> None:
        """Confirm the competition publication."""
        self.confirm_publish_button.scroll_into_view_if_needed()
        expect(self.confirm_publish_button).to_be_enabled(timeout=2000)
        self.confirm_publish_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed



    def close_published_message(self) -> None:
        """Close the competition published confirmation message."""
        expect(self.published_close_button).to_be_visible(timeout=2000)
        expect(self.published_close_button).to_be_enabled(timeout=2000)
        self.published_close_button.click()
        self.page.wait_for_timeout(3000)# Wait for the region selection to be processed


    def skip_post_creation_setup(self) -> None:
        """Skip optional post-creation setup when displayed."""
        expect(self.skip_button).to_be_visible(timeout=2000)
        expect(self.skip_button).to_be_enabled(timeout=2000)
        self.skip_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed

    def go_back(self) -> None:
        """Return from the competition completion screen."""
        expect(self.back_button).to_be_visible(timeout=2000)
        expect(self.back_button).to_be_enabled(timeout=2000)
        self.back_button.click()
    
        self.page.wait_for_timeout( 10000)  # Wait for the region selection to be processed

#--------------------------------------

 #evnt attendee competition creation workflow methods

    def select_event_attendee_competition(self) -> None:
        """Open the event attendee competition creation form."""
        self.new_competition.click()
        expect(self.event_attendee_competition_card).to_be_visible(timeout=2000)
        self.event_attendee_competition_card.click()
        expect(self.event_continue_button).to_be_enabled()
        self.event_continue_button.click()
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed   