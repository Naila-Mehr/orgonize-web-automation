
# """
# Events page object for creating and managing events.
# """
import re
import json
from playwright.sync_api import Page , expect
from pages.base_page import BasePage
from pathlib import Path
#
#


class OtherTicketPage(BasePage):
    """Events creation and management page."""

    def __init__(self, page: Page):
        super().__init__(page)

         # Event Type & Interaction Section get_by_test_ids
        self.event_menu = page.get_by_role("option", name="Events")
        self.new_event = page.get_by_test_id("create-new-event-btn")


        self.event_type_orgonize = page.get_by_test_id('[data-testid="orgonize-create-event-btn"]')
        self.event_type_otherticket = page.get_by_test_id("list-your-event-with-credits-btn")


        self.event_type_private = page.get_by_test_id('[data-testid="event-type-private-option"]')
        self.event_type_public = page.get_by_test_id('[data-testid="event-type-public-option"]')

        self.event_input = page.get_by_test_id("event-name-input")


        self.communication_notice_board = page.get_by_test_id("chat-type-noticeboard-option")

        self.communication_chat_room = page.get_by_test_id('[data-testid="chat-type-fullchatroom-option"]')

        self.event_sharing_toggle = page.get_by_test_id('[data-testid="generic-toggle-container"]')

        self.next_button = page.get_by_test_id("event-type-next-update-btn")
        self.category_popup_close = page.get_by_test_id("button:has(img[alt='close'])")


#------------------------------------------------------------------------------------------------------------------------------

    def navigate_to_events(self) -> None:
        """Navigate to Event Creation page."""
        self.logger.info("Navigating to Events page")

        expect(self.event_menu).to_be_visible()
        expect(self.event_menu).to_be_enabled()

        with self.page.expect_response(
                lambda r: "GetEventsDashboardListing" in r.url and r.ok
        ):
            self.event_menu.click()

        expect(self.new_event).to_be_visible()
        expect(self.new_event).to_be_enabled()

        with self.page.expect_response(
                lambda r: "CheckCreditSufficiency" in r.url and r.ok
        ):
            self.new_event.click()

    def select_system_type(self) -> None:
        """Open and configure Other Ticket Provider event type."""

        self.logger.info(
            "Navigating to Other Ticket Provider event creation page"
        )

        self.page.goto(
            "https://staging.orgonize.com/NewEvents/new?isOtherTicketProvider=true",
            wait_until="commit",
            timeout=30000,
        )

        self.logger.info("Selecting Public event type")

        expect(self.communication_notice_board).to_be_visible(timeout=15000)
        expect(self.communication_notice_board).to_be_enabled()

        self.logger.info("Public event type selected")
        self.page.wait_for_timeout(1500)  # Wait for the region selection to be processed



    def select_communication_type(self) -> None:
        """Select communication type."""
        self.communication_notice_board.scroll_into_view_if_needed()
        expect(self.communication_notice_board).to_be_enabled(timeout=2000)
        self.communication_notice_board.click()
        self.page.wait_for_timeout(1500)

    def click_next(self) -> None:
        """Advance to the next creation step."""
        self.next_button.scroll_into_view_if_needed()
        expect(self.next_button).to_be_enabled(timeout=2000)
        self.next_button.click()
        self.page.wait_for_timeout(15000) 



        



