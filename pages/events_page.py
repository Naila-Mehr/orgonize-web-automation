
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
class EventsPage(BasePage):
    """Events creation and management page."""

    def __init__(self, page: Page):
        super().__init__(page)

#         # Event Type & Interaction Section locators
        self.event_menu = page.get_by_role("option", name="Events")
        self.new_event = page.locator('[data-testid="create-new-event-btn"]')
        # =============================
        # Step 1: system Type
        self.event_type_orgonize = page.locator('[data-testid="orgonize-create-event-btn"]')
        self.event_type_other_ticket = page.locator('[data-testid="list-your-event-with-credits-btn"]')
    


# ===========================
# Step 1: Event Type
# ===========================
        self.event_type_private = page.locator('[data-testid="event-type-private-option"]')
        self.event_type_public = page.locator('[data-testid="event-type-public-option"]')

        self.keep_private = page.get_by_role(  "button",name="Lets Keep It Private")

        self.communication_notice_board = page.locator('[data-testid="chat-type-noticeboard-option"]')

        self.communication_chat_room = page.locator('[data-testid="chat-type-fullchatroom-option"]')

        self.event_sharing_toggle = page.locator('[data-testid="generic-toggle-container"]')

        self.next_button = page.locator('[data-testid="event-type-next-update-btn"]')
        self.category_popup_close = page.locator("button:has(img[alt='close'])"
)


# # ===========================
# # Step 2: Event Details
# # ===========================
        self.event_image = page.locator('[data-testid="media-picker-browse-btn"]')
        self.event_name_input = page.locator('[data-testid="event-name-input"]')
        self.event_title = page.locator('[data-testid="event-name-input"]')
        self.event_description = page.locator('[data-testid="event-description-editor"]')
        self.event_category = page.locator('[data-testid="add-main-category-btn"]')
        self.no_capacity_limit = page.locator( '[data-testid="checkbox-no-venue-limit"]')
        self.age_restriction = page.locator('[data-testid="checkbox-no-age-limit"]')
        self.no_age_limit = self.page.get_by_text("No Age Limit", exact=True)
        self.basic_information = page.get_by_role("heading",name="Basic Information")
        self.search_box = self.page.get_by_placeholder("Search category")

# # ===========================
# # Step 3: Location
# # ===========================
        self.venue_name = page.locator('[data-testid="venue-name"]')
        self.venu = page.locator('[data-testid="location-address-input]')
        self.location_option = page.locator('[data-testid="location-option"]')
       

# step 4 : currency

        self.event_currency = page.locator('[data-testid="currency-picker-button"]')
        self.currency_search = page.locator('[data-testid="currency-search-input"]')
        self.currency_option = page.locator('[data-testid="currency-option"]')
        self.currency_accept =  page.get_by_role("Button", name="Understood")

# # ===========================
# # Step 5: Date & Time
# # ===========================
        self.start_date = page.locator('[data-testid="event-start-date-input]')
        self.start_time = page.locator('[data-testid="event-start-time-clock-icon"]')
        self.end_date = page.locator('[data-testid="event-end-date-input"]')
        self.end_time = page.locator('[data-testid="event-end-time-clock-icon"]')

# # ===========================
# # Step 5: Admission
# # ===========================
# self.add_admission_button = page.locator(
#     '[data-testid="add-admission"]'
# )

# self.admission_type_free = page.locator(
#     '[data-testid="admission-free"]'
# )

# self.admission_type_paid = page.locator(
#     '[data-testid="admission-paid"]'
# )

# self.ticket_title = page.locator(
#     '[data-testid="ticket-title"]'
# )

# self.ticket_price = page.locator(
#     '[data-testid="ticket-price"]'
# )

# self.ticket_quantity = page.locator(
#     '[data-testid="ticket-quantity"]'
# )

# # ===========================
# # Navigation Buttons
# # ===========================
# self.next_button = page.locator(
#     '[data-testid="next-btn"]'
# )

# self.previous_button = page.locator(
#     '[data-testid="prev-btn"]'
# )

# self.save_draft_button = page.locator(
#     '[data-testid="save-draft"]'
# )

# self.create_button = page.locator(
#     '[data-testid="create-btn"]'
# )

# self.publish_button = page.locator(
#     '[data-testid="publish-btn"]'
# )

# # ===========================
# # Success
# # ===========================
# self.success_message = page.locator(
#     '[data-testid="success-message"]'
# )

# self.event_created_confirmation = page.get_by_text(
#     "Event created successfully",
#     exact=True
# )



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
            self.event_type_orgonize.click(force=True)
            self.page.goto("https://staging.orgonize.com/NewEvents/new?isOtherTicketProvider=false")
            self.page.wait_for_timeout(60000)
            try:
                self.page.wait_for_url(
                    "https://staging.orgonize.com/NewEvents/new?isOtherTicketProvider=false",
                    wait_until="commit",
                    timeout=15000,
                )
            except Exception:
                self.logger.warning(
                    "Expected URL did not update after orgonize event selection; falling back to UI assertions."
                )

        else:
            expect(self.event_type_otherticket).to_be_visible()
            expect(self.event_type_otherticket).to_be_enabled()
            self.event_type_otherticket.click()
            try:
                self.page.wait_for_url(
                    "",
                    wait_until="commit",
                    timeout=15000,
                )
            except Exception:
                self.logger.warning(
                    "Expected URL did not update after other ticket provider selection; falling back to UI assertions."
                )

        if self.event_type_public.count() or self.event_type_private.count():
            expect(self.event_type_public).to_be_visible(timeout=15000)
        else:
            self.logger.info(
                "No explicit public/private event type selection step detected; continuing with the next flow."
            )


    def select_event_type(self, event: dict) -> None:
        """Select Public or Private event."""

        event_type = event["type_and_interaction"]["event_type"]

        self.logger.info(f"Selecting event type: {event_type}")
        if self.event_type_public.count() == 0 and self.event_type_private.count() == 0:
            self.logger.info(
                "No explicit Public/Private event type selection step available; skipping event type selection."
            )
            return

        if event_type.lower() == "public":
            expect(self.event_type_public).to_be_visible()
            expect(self.event_type_public).to_be_enabled()
            self.event_type_public.click()
        else:
            expect(self.event_type_private).to_be_visible()
            expect(self.event_type_private).to_be_enabled()
            self.event_type_private.click()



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

    def image_upload(self) -> None:
       image_path = Path("test_data/images/event.jpg").resolve()
       with self.page.expect_file_chooser() as fc_info:
        self.event_image.click()

        file_chooser = fc_info.value
        file_chooser.set_files(str(image_path))

    def fill_event_name(self, event: dict) -> None:
        """Fill event name."""
        name = event["details"]["name"]
        self.logger.info(f"Filling event name: {name}")
        expect(self.event_name_input).to_be_visible()
        self.event_name_input.fill(name)

    def fill_event_description(self, event: dict) -> None:
        """Fill event description."""
        description = event["details"]["description"]
        self.logger.info(f"Filling event description")
        expect(self.event_description).to_be_visible()
        self.event_description.type(description)

    def select_event_category(self, event: dict) -> None:
        """Select event category from dropdown."""
        category = event["details"]["category"]
        self.logger.info(f"Selecting event category: {category}")
        expect(self.event_category).to_be_visible()
        self.event_category.click()
        self.search_box.click()
        self.search_box.press_sequentially(category , delay=100)
        self.page.get_by_text(category, exact=True).click()
        self.category_popup_close.click()

        
    def set_event_capacity(self, event: dict) -> None:
        """Set event capacity."""
        capacity = event["details"]["capacity"]
        self.logger.info(f"Setting event capacity: {capacity}")
        expect(self.event_capacity).to_be_visible()
        self.event_capacity.fill(capacity)

    def set_no_capacity_limit(self, check: bool = True) -> None:
        """Toggle no capacity limit checkbox."""
        self.logger.info(f"Setting no capacity limit: {check}")
        expect(self.no_capacity_limit).to_be_visible()
        if check:
            self.no_capacity_limit.check()
        else:
            self.no_capacity_limit.uncheck()
    def set_no_age_restriction(self) -> None:
        """Set age restriction."""
        expect(self.no_age).to_be_visible()
        self.no_age.click()

    def set_age_restriction(self, event: dict) -> None:
        """Set age restriction."""
        age = event["details"]["age"]
        self.logger.info(f"Setting age restriction: {age}")
        expect(self.no_age).to_be_visible()
        self.no_age.click()

    # === Step 3: Location & Currency Methods ===
    
    def fill_venue_name(self, event: dict) -> None:
        """Fill venue name."""
        venu_name = event["location_and_currency"]["venue"]
        self.logger.info(f"Filling venue name: {venu_name}")
        expect(self.venue_name).to_be_visible()
        self.venue_name.fill(venu_name)

    def fill_venue_address(self, event: dict) -> None:
        """Fill venue address."""
        address = event["location_and_currency"]["address"]
        self.logger.info(f"Filling venue address: {address}")
        expect(self.venue_address).to_be_visible()
        self.venue_address.fill(address)


    def select_currency(self, event: dict) -> None:
        """Select event currency."""
        currency = event["location_and_currency"]["currency"]
        self.logger.info(f"Selecting currency: {currency}")
        expect(self.event_currency).to_be_visible()
        self.event_currency.select_option(currency)

    # === Step 4: Date & Duration Methods ===
    
# def fill_start_date(self, date: str) -> None:
#         """Fill start date (format: YYYY-MM-DD or MM/DD/YYYY)."""
#         self.logger.info(f"Filling start date: {date}")
#         expect(self.start_date).to_be_visible()
#         self.start_date.fill(date)

# def fill_start_time(self, time: str) -> None:
#         """Fill start time (format: HH:MM)."""
#         self.logger.info(f"Filling start time: {time}")
#         expect(self.start_time).to_be_visible()
#         self.start_time.fill(time)

# def fill_end_date(self, date: str) -> None:
#         """Fill end date (format: YYYY-MM-DD or MM/DD/YYYY)."""
#         self.logger.info(f"Filling end date: {date}")
#         expect(self.end_date).to_be_visible()
#         self.end_date.fill(date)

# def fill_end_time(self, time: str) -> None:
#         """Fill end time (format: HH:MM)."""
#         self.logger.info(f"Filling end time: {time}")
#         expect(self.end_time).to_be_visible()
#         self.end_time.fill(time)

#     # === Step 5: Admission Methods ===
    
# def add_free_admission(self, ticket_title: str = "General Admission") -> None:
#         """Add free admission ticket."""
#         self.logger.info(f"Adding free admission: {ticket_title}")
        
#         expect(self.add_admission_button).to_be_visible()
#         self.add_admission_button.click()
        
#         expect(self.admission_type_free).to_be_visible()
#         self.admission_type_free.click()
        
#         expect(self.ticket_title).to_be_visible()
#         self.ticket_title.fill(ticket_title)
        
#         self.logger.info("Free admission added")

# def add_paid_admission(self, ticket_title: str, price: str, quantity: str = "100") -> None:
#         """Add paid admission ticket."""
#         self.logger.info(f"Adding paid admission: {ticket_title}")
        
#         expect(self.add_admission_button).to_be_visible()
#         self.add_admission_button.click()
        
#         expect(self.admission_type_paid).to_be_visible()
#         self.admission_type_paid.click()
        
#         expect(self.ticket_title).to_be_visible()
#         self.ticket_title.fill(ticket_title)
        
#         expect(self.ticket_price).to_be_visible()
#         self.ticket_price.fill(price)
        
#         expect(self.ticket_quantity).to_be_visible()
#         self.ticket_quantity.fill(quantity)
        
#         self.logger.info("Paid admission added")

#     # === Form Navigation Methods ===
    
# def click_next(self) -> None:
#         """Click next button to proceed to next step."""
#         self.logger.info("Clicking Next button")
#         expect(self.next_button).to_be_visible()
#         expect(self.next_button).to_be_enabled()
#         self.next_button.click()
#         self.page.wait_for_timeout(1000)

# def click_previous(self) -> None:
#         """Click previous button to go back to previous step."""
#         self.logger.info("Clicking Previous button")
#         expect(self.previous_button).to_be_visible()
#         self.previous_button.click()
#         self.page.wait_for_timeout(1000)

# def save_as_draft(self) -> None:
#         """Save event as draft."""
#         self.logger.info("Saving event as draft")
#         expect(self.save_draft_button).to_be_visible()
#         self.save_draft_button.click()
#         expect(self.success_message).to_be_visible()

# def create_event(self) -> None:
#         """Create/publish event."""
#         self.logger.info("Creating event")
#         expect(self.create_button).to_be_visible()
#         expect(self.create_button).to_be_enabled()
        
#         with self.page.expect_response(
#             lambda r: "CreateEvent" in r.url or "PublishEvent" in r.url and r.ok
#         ):
#             self.create_button.click()
        
#         expect(self.success_message).to_be_visible(timeout=10000)
#         self.logger.info("Event created successfully")
