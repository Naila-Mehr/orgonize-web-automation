
# """
# Events page object for creating and managing events.
# """
import re
import json
from playwright.sync_api import Page , expect
from pages.base_page import BasePage
#
#
class EventsPage(BasePage):
    """Events creation and management page."""

    def __init__(self, page: Page):
        super().__init__(page)

#         # Event Type & Interaction Section locators
        self.event_menu =page.get_by_role("option", name="Events")
        self.new_event = page.get_by_test_id("create-new-event-btn")
        self.event_type_orgonize = page.locator('[data-testid="orgonize-create-event-btn"]')
        self.event_type_otherticket = page.locator('[data-testid="list-your-event-with-credits-btn"]')
        self.event_type_public = page.locator('[data-testid="event-type-public-option"]')
        self.event_type_private = page.locator('[data-testid="event-type-private-option"]')
        self.keep_private = page.get_by_role("button", name="Lets Keep It Private")
        self.communication_notice_board = page.get_by_test_id("chat-type-noticeboard-option")
        self.communication_chat_room = page.get_by_test_id("chat-type-fullchatroom-option")
        self.event_sharing_toggle = page.locator("#eventChat span")
        self.next_button = page.locator('[data-testid="event-type-next-update-btn"]')
        self.basic_information = page.get_by_role("heading", name="Basic Information")

#         # Event Details Section
        self.event_image_upload = page.get_by_test_id("media-picker-browse-btn")
        self.event_title = page.get_by_test_id("event-name-input")
        self.event_description = page.get_by_test_id("event-description-editor")
        self.age_limit_select = page.get_by_test_id("checkbox-no-age-limit")
        self.no_capacity_limit = page.get_by_test_id("checkbox-no-venue-limit")
#
#         # Categories
        self.main_category_select = page.get_by_test_id("add-main-category-btn")
        self.sub_categories_select = page.get_by_test_id("sub-category-list")
#
#         # Additional Info
        self.event_hashtags = page.get_by_test_id("hashtags-input")
        self.event_media = page.get_by_test_id("media-picker-browse-btn")
        self.sponsor_logo = page.get_by_test_id("media-picker-browse-btn")
        self.sponsor_website = page.get_by_test_id("sponsor-weblink-input")
        self.add_sponsor_button = page.get_by_test_id("add-sponsor-btn")
#
#         # Contact Details
        self.contact_number = page.locator('input[formcontrolname="PhoneNumber"]')
        self.event_website = page.get_by_test_id("event-website-input")
        self.event_email = page.get_by_test_id("event-email-input")


#
#         # Location & Currency
#         self.venue_name = page.get_by_test_id("venue-name")
#         self.venue_address = page.get_by_test_id("venue-address")
#         self.event_currency = page.get_by_test_id("event-currency")
#         self.save_as_draft = page.get_by_role("button", name="Save as Draft")
#
#         # Date & Time
#         self.start_date = page.get_by_test_id("start-date")
#         self.start_time = page.get_by_test_id("start-time")
#         self.end_date = page.get_by_test_id("end-date")
#         self.end_time = page.get_by_test_id("end-time")
#         self.repeat_behavior = page.get_by_test_id("repeat-behavior")
#
#         # Admission Section
#         self.add_admission_button = page.get_by_role("button", name="Add Admission Type")
#         self.admission_type_paid = page.get_by_test_id("admission-type-paid")
#         self.admission_type_free = page.get_by_test_id("admission-type-free")
#         self.admission_type_door = page.get_by_test_id("admission-type-door")
#
#         # Ticket Details (Paid)
#         self.ticket_title = page.get_by_test_id("ticket-title")
#         self.ticket_price = page.get_by_test_id("ticket-price")
#         self.ticket_quantity = page.get_by_test_id("ticket-quantity")
#         self.guest_per_order_limit = page.get_by_test_id("guest-per-order-limit")
#         self.booking_fee = page.get_by_test_id("booking-fee")
#         self.ticket_terms = page.get_by_test_id("ticket-terms")
#
#         # Refund Policy
#         self.refund_no_refunds = page.get_by_test_id("refund-no-refunds")
#         self.refund_all_time = page.get_by_test_id("refund-all-time")
#         self.refund_before_days = page.get_by_test_id("refund-before-days")
#
#         # Form Actions
#         self.create_button = page.get_by_role("button", name="Create")
#         self.cancel_button = page.get_by_role("button", name="Cancel")
# move to event page

    from playwright.sync_api import expect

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

    def select_system_type(self, event: dict) -> None:
        """Select event system type."""

        system_type = event["type_and_interaction"]["system_type"]

        self.logger.info(f"Selecting system type: {system_type}")

        if system_type.lower() == "orgonize":

            expect(self.event_type_orgonize).to_be_attached()
            expect(self.event_type_orgonize).to_be_visible()
            expect(self.event_type_orgonize).to_be_enabled()
            is_connected = self.event_type_orgonize.evaluate("el => el.isConnected")
            self.logger.info(f"Connected: {is_connected}")
            self.logger.info(f"Disabled: {self.event_type_orgonize.evaluate('el => el.disabled')}")
            self.logger.info(f"Pointer Events: {self.event_type_orgonize.evaluate('el => getComputedStyle(el).pointerEvents')}")
            self.logger.info(f"Bounding Box: {self.event_type_orgonize.bounding_box()}")
            self.event_type_orgonize.click()
            self.page.wait_for_url(
                "**/NewEvents/new?isOtherTicketProvider=false"
            )

        else:

            expect(self.event_type_otherticket).to_be_visible()
            expect(self.event_type_otherticket).to_be_enabled()
            self.event_type_otherticket.click()
            self.page.wait_for_url(
                "**/NewEvents/new?isOtherTicketProvider=true"
            )


    def select_event_type(self, event: dict) -> None:
        """Select Public or Private event."""

        event_type = event["type_and_interaction"]["event_type"]

        self.logger.info(f"Selecting event type: {event_type}")
        if event_type.lower() == "public":
            expect(self.event_type_public).to_be_visible()
            expect(self.event_type_public).to_be_enabled()
            self.event_type_public.click()

        else:
            expect(self.event_type_private).click()



    def select_communication_type(self, event: dict) -> None:
        """Select communication type."""

        comm_type = event["type_and_interaction"]["communication_type"]

        self.logger.info(f"Selecting communication type: {comm_type}")

        if comm_type.lower() == "notice-board":
          expect(self.communication_notice_board).to_be_visible()
          expect(self.communication_notice_board).to_be_enabled()
          self.communication_notice_board.click()

        else:
            self.communication_chat_room.click()




    def enable_event_sharing(self) -> None:
        """Enable event sharing."""

        self.logger.info("Enable Event Sharing")

        expect(self.event_sharing_toggle).to_be_visible()
        expect(self.event_sharing_toggle).to_be_enabled()
        self.event_sharing_toggle.click()
        expect(self.next_button).to_be_visible()
        expect(self.next_button).to_be_enabled()

        with self.page.expect_response(
                lambda r: "SaveEventType" in r.url and r.ok
        ):
            self.next_button.click()
        expect(self.basic_information).to_be_visible()

# Event image upload








#
#     async def fill_event_title(self, title: str) -> None:
#         """Fill event title."""
#         self.logger.info(f"Filling event title: {title}")
#         await self.event_title.fill(title)
#
#     async def fill_event_description(self, description: str) -> None:
#         """Fill event description."""
#         self.logger.info(f"Filling event description")
#         await self.event_description.fill(description)
#
#     async def select_age_limit(self, age_limit: str) -> None:
#         """
#         Select age limit.
#
#         Args:
#             age_limit: 'none', '16+', '18+', '21+'
#         """
#         self.logger.info(f"Selecting age limit: {age_limit}")
#         await self.age_limit_select.click()
#         await self.page.get_by_role("option", name=age_limit).click()
#
#     async def set_max_capacity(self, capacity: str) -> None:
#         """Set maximum capacity."""
#         self.logger.info(f"Setting max capacity: {capacity}")
#         await self.max_capacity.fill(capacity)
#
#     async def set_no_capacity_limit(self) -> None:
#         """Set no capacity limit."""
#         self.logger.info("Setting no capacity limit")
#         await self.no_capacity_limit.click()
#
#     async def select_main_category(self, category: str) -> None:
#         """Select main event category."""
#         self.logger.info(f"Selecting main category: {category}")
#         await self.main_category_select.click()
#         await self.page.get_by_role("option", name=category).click()
#
#     async def fill_venue_name(self, venue: str) -> None:
#         """Fill venue name."""
#         self.logger.info(f"Filling venue name: {venue}")
#         await self.venue_name.fill(venue)
#
#     async def fill_venue_address(self, address: str) -> None:
#         """Fill venue address."""
#         self.logger.info(f"Filling venue address: {address}")
#         await self.venue_address.fill(address)
#
#     async def select_currency(self, currency: str) -> None:
#         """Select event currency."""
#         self.logger.info(f"Selecting currency: {currency}")
#         await self.event_currency.click()
#         await self.page.get_by_role("option", name=currency).click()
#
#     async def fill_start_date(self, date: str) -> None:
#         """Fill start date."""
#         self.logger.info(f"Filling start date: {date}")
#         await self.start_date.fill(date)
#
#     async def fill_start_time(self, time: str) -> None:
#         """Fill start time."""
#         self.logger.info(f"Filling start time: {time}")
#         await self.start_time.fill(time)
#
#     async def fill_end_date(self, date: str) -> None:
#         """Fill end date."""
#         self.logger.info(f"Filling end date: {date}")
#         await self.end_date.fill(date)
#
#     async def fill_end_time(self, time: str) -> None:
#         """Fill end time."""
#         self.logger.info(f"Filling end time: {time}")
#         await self.end_time.fill(time)
#
#     async def add_paid_ticket(self, ticket_data: dict) -> None:
#         """
#         Add paid ticket admission.
#
#         Args:
#             ticket_data: Dictionary with ticket details
#                 - title: str
#                 - price: str
#                 - quantity: str
#         """
#         self.logger.info("Adding paid ticket")
#         await self.add_admission_button.click()
#         await self.admission_type_paid.click()
#
#         if "title" in ticket_data:
#             await self.ticket_title.fill(ticket_data["title"])
#         if "price" in ticket_data:
#             await self.ticket_price.fill(ticket_data["price"])
#         if "quantity" in ticket_data:
#             await self.ticket_quantity.fill(ticket_data["quantity"])
#
#     async def add_free_ticket(self, ticket_data: dict) -> None:
#         """
#         Add free ticket admission.
#
#         Args:
#             ticket_data: Dictionary with ticket details
#                 - title: str
#                 - quantity: str
#         """
#         self.logger.info("Adding free ticket")
#         await self.add_admission_button.click()
#         await self.admission_type_free.click()
#
#         if "title" in ticket_data:
#             await self.ticket_title.fill(ticket_data["title"])
#         if "quantity" in ticket_data:
#             await self.ticket_quantity.fill(ticket_data["quantity"])
#
#     async def set_refund_policy(self, policy: str) -> None:
#         """
#         Set refund policy.
#
#         Args:
#             policy: 'no-refunds', 'all-time', or 'before-days'
#         """
#         self.logger.info(f"Setting refund policy: {policy}")
#         if policy == "no-refunds":
#             await self.refund_no_refunds.click()
#         elif policy == "all-time":
#             await self.refund_all_time.click()
#         else:
#             await self.refund_before_days.click()
#
#     async def save_as_draft(self) -> None:
#         """Save event as draft."""
#         self.logger.info("Saving event as draft")
#         await self.save_as_draft.click()
#
#     async def create_event(self) -> None:
#         """Create event."""
#         self.logger.info("Creating event")
#         await self.create_button.click()
#
#     async def is_create_event_page_visible(self) -> bool:
#         """Verify create event page is visible."""
#         self.logger.info("Verifying create event page")
#         return await self.is_visible(self.event_title)
#
#     async def create_basic_event(self, event_data: dict) -> None:
#         """
#         Create event with basic details.
#
#         Args:
#             event_data: Dictionary with event information
#                 - title: str
#                 - type: str (public/private)
#                 - venue: str
#                 - address: str
#                 - start_date: str
#                 - start_time: str
#                 - end_date: str
#                 - end_time: str
#                 - category: str
#         """
#         self.logger.info("Creating basic event")
#
#         await self.select_event_type(event_data.get("type", "public"))
#         await self.select_communication_type("notice-board")
#         await self.enable_event_sharing()
#         await self.next_button.click()
#
#         await self.fill_event_title(event_data["title"])
#         await self.select_age_limit("none")
#         await self.select_main_category(event_data.get("category", "Music"))
#         await self.next_button.click()
#
#         await self.fill_venue_name(event_data.get("venue", "Test Venue"))
#         await self.fill_venue_address(event_data.get("address", "123 Main St"))
#         await self.select_currency("EUR")
#         await self.next_button.click()
#
#         await self.fill_start_date(event_data.get("start_date", "01/01/2025"))
#         await self.fill_start_time(event_data.get("start_time", "18:00"))
#         await self.fill_end_date(event_data.get("end_date", "01/01/2025"))
#         await self.fill_end_time(event_data.get("end_time", "23:00"))
#         await self.next_button.click()
#
#         self.logger.info("Basic event details filled")
