"""
Generated Event Page Object Model for Orgonize Event Creation.
Handles the complete event creation workflow.
"""

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class GeneratedEventPage(BasePage):
    """Page object for creating and managing events in Orgonize."""

    def __init__(self, page: Page):
        super().__init__(page)

        # Navigation & Header
        self.back_button = page.locator('button:has-text("← ")')
        self.page_title = page.get_by_text("Organize Event Creation")
        
        # Step Indicators
        self.step_type_interaction = page.locator('[data-testid="step-type-interaction"]')
        self.step_event_details = page.locator('[data-testid="step-event-details"]')
        self.step_location_currency = page.locator('[data-testid="step-location-currency"]')
        self.step_date_duration = page.locator('[data-testid="step-date-duration"]')
        self.step_admission = page.locator('[data-testid="step-admission"]')
        self.step_summary = page.locator('[data-testid="step-summary"]')

        # === Step 1: Type & Interaction ===
        # Event Type Selection
        self.event_type_public = page.locator(
            '[data-testid="event-type-public"], button:has-text("PUBLIC")'
        )
        self.event_type_private = page.locator(
            '[data-testid="event-type-private"], button:has-text("PRIVATE")'
        )
        
        # Event Communication
        self.communication_notice_board = page.locator(
            '[data-testid="communication-notice-board"], button:has-text("NOTICE BOARD")'
        )
        self.communication_full_chat = page.locator(
            '[data-testid="communication-full-chat"], button:has-text("FULL CHAT ROOM")'
        )
        
        # === Step 2: Event Details ===
        self.event_name_input = page.locator(
            '[data-testid="event-name-input"], [formcontrolname="EventName"]'
        )
        self.event_description = page.locator(
            '[data-testid="event-description"], textarea[formcontrolname="Description"]'
        )
        self.event_category = page.locator(
            '[data-testid="event-category"], select[formcontrolname="Category"]'
        )
        self.event_capacity = page.locator(
            '[data-testid="event-capacity"], input[formcontrolname="Capacity"]'
        )
        self.no_capacity_limit = page.locator(
            '[data-testid="no-capacity-limit"], input[formcontrolname="NoCapacityLimit"]'
        )
        self.age_restriction = page.locator(
            '[data-testid="age-restriction"], input[formcontrolname="AgeRestriction"]'
        )
        
        # === Step 3: Location & Currency ===
        self.venue_name = page.locator(
            '[data-testid="venue-name"], input[formcontrolname="VenueName"]'
        )
        self.venue_address = page.locator(
            '[data-testid="venue-address"], input[formcontrolname="Address"]'
        )
        self.venue_city = page.locator(
            '[data-testid="venue-city"], input[formcontrolname="City"]'
        )
        self.venue_country = page.locator(
            '[data-testid="venue-country"], select[formcontrolname="Country"]'
        )
        self.event_currency = page.locator(
            '[data-testid="event-currency"], select[formcontrolname="Currency"]'
        )
        
        # === Step 4: Date & Duration ===
        self.start_date = page.locator(
            '[data-testid="start-date"], input[formcontrolname="StartDate"]'
        )
        self.start_time = page.locator(
            '[data-testid="start-time"], input[formcontrolname="StartTime"]'
        )
        self.end_date = page.locator(
            '[data-testid="end-date"], input[formcontrolname="EndDate"]'
        )
        self.end_time = page.locator(
            '[data-testid="end-time"], input[formcontrolname="EndTime"]'
        )
        
        # === Step 5: Admission ===
        self.add_admission_button = page.locator(
            '[data-testid="add-admission"], button:has-text("Add Admission")'
        )
        self.admission_type_free = page.locator(
            '[data-testid="admission-free"], button:has-text("Free")'
        )
        self.admission_type_paid = page.locator(
            '[data-testid="admission-paid"], button:has-text("Paid")'
        )
        self.ticket_title = page.locator(
            '[data-testid="ticket-title"], input[formcontrolname="TicketTitle"]'
        )
        self.ticket_price = page.locator(
            '[data-testid="ticket-price"], input[formcontrolname="Price"]'
        )
        self.ticket_quantity = page.locator(
            '[data-testid="ticket-quantity"], input[formcontrolname="Quantity"]'
        )
        
        # Form Navigation
        self.next_button = page.locator('[data-testid="next-btn"], button:has-text("Next")')
        self.previous_button = page.locator('[data-testid="prev-btn"], button:has-text("Previous")')
        self.save_draft_button = page.locator('[data-testid="save-draft"], button:has-text("Save as Draft")')
        self.create_button = page.locator('[data-testid="create-btn"], button:has-text("Create")')
        self.publish_button = page.locator('[data-testid="publish-btn"], button:has-text("Publish")')
        
        # Success Message
        self.success_message = page.locator('[data-testid="success-message"]')
        self.event_created_confirmation = page.get_by_text("Event created successfully")

    # === Step 1: Type & Interaction Methods ===
    
    def select_event_type(self, event_type: str = "public") -> None:
        """Select event type (public or private)."""
        self.logger.info(f"Selecting event type: {event_type}")
        
        if event_type.lower() == "public":
            expect(self.event_type_public).to_be_visible()
            self.event_type_public.click()
        else:
            expect(self.event_type_private).to_be_visible()
            self.event_type_private.click()
        
        self.logger.info(f"Event type selected: {event_type}")

    def select_communication_type(self, comm_type: str = "notice-board") -> None:
        """Select event communication type (notice-board or full-chat-room)."""
        self.logger.info(f"Selecting communication type: {comm_type}")
        
        if comm_type.lower() == "notice-board":
            expect(self.communication_notice_board).to_be_visible()
            self.communication_notice_board.click()
        else:
            expect(self.communication_full_chat).to_be_visible()
            self.communication_full_chat.click()
        
        self.logger.info(f"Communication type selected: {comm_type}")

    # === Step 2: Event Details Methods ===
    
    def fill_event_name(self, name: str) -> None:
        """Fill event name."""
        self.logger.info(f"Filling event name: {name}")
        expect(self.event_name_input).to_be_visible()
        self.event_name_input.fill(name)

    def fill_event_description(self, description: str) -> None:
        """Fill event description."""
        self.logger.info(f"Filling event description")
        expect(self.event_description).to_be_visible()
        self.event_description.fill(description)

    def select_event_category(self, category: str) -> None:
        """Select event category from dropdown."""
        self.logger.info(f"Selecting event category: {category}")
        expect(self.event_category).to_be_visible()
        self.event_category.select_option(category)

    def set_event_capacity(self, capacity: str) -> None:
        """Set event capacity."""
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

    def set_age_restriction(self, age: str) -> None:
        """Set age restriction."""
        self.logger.info(f"Setting age restriction: {age}")
        expect(self.age_restriction).to_be_visible()
        self.age_restriction.select_option(age)

    # === Step 3: Location & Currency Methods ===
    
    def fill_venue_name(self, name: str) -> None:
        """Fill venue name."""
        self.logger.info(f"Filling venue name: {name}")
        expect(self.venue_name).to_be_visible()
        self.venue_name.fill(name)

    def fill_venue_address(self, address: str) -> None:
        """Fill venue address."""
        self.logger.info(f"Filling venue address: {address}")
        expect(self.venue_address).to_be_visible()
        self.venue_address.fill(address)

    def fill_venue_city(self, city: str) -> None:
        """Fill venue city."""
        self.logger.info(f"Filling venue city: {city}")
        expect(self.venue_city).to_be_visible()
        self.venue_city.fill(city)

    def select_venue_country(self, country: str) -> None:
        """Select venue country."""
        self.logger.info(f"Selecting venue country: {country}")
        expect(self.venue_country).to_be_visible()
        self.venue_country.select_option(country)

    def select_currency(self, currency: str) -> None:
        """Select event currency."""
        self.logger.info(f"Selecting currency: {currency}")
        expect(self.event_currency).to_be_visible()
        self.event_currency.select_option(currency)

    # === Step 4: Date & Duration Methods ===
    
    def fill_start_date(self, date: str) -> None:
        """Fill start date (format: YYYY-MM-DD or MM/DD/YYYY)."""
        self.logger.info(f"Filling start date: {date}")
        expect(self.start_date).to_be_visible()
        self.start_date.fill(date)

    def fill_start_time(self, time: str) -> None:
        """Fill start time (format: HH:MM)."""
        self.logger.info(f"Filling start time: {time}")
        expect(self.start_time).to_be_visible()
        self.start_time.fill(time)

    def fill_end_date(self, date: str) -> None:
        """Fill end date (format: YYYY-MM-DD or MM/DD/YYYY)."""
        self.logger.info(f"Filling end date: {date}")
        expect(self.end_date).to_be_visible()
        self.end_date.fill(date)

    def fill_end_time(self, time: str) -> None:
        """Fill end time (format: HH:MM)."""
        self.logger.info(f"Filling end time: {time}")
        expect(self.end_time).to_be_visible()
        self.end_time.fill(time)

    # === Step 5: Admission Methods ===
    
    def add_free_admission(self, ticket_title: str = "General Admission") -> None:
        """Add free admission ticket."""
        self.logger.info(f"Adding free admission: {ticket_title}")
        
        expect(self.add_admission_button).to_be_visible()
        self.add_admission_button.click()
        
        expect(self.admission_type_free).to_be_visible()
        self.admission_type_free.click()
        
        expect(self.ticket_title).to_be_visible()
        self.ticket_title.fill(ticket_title)
        
        self.logger.info("Free admission added")

    def add_paid_admission(self, ticket_title: str, price: str, quantity: str = "100") -> None:
        """Add paid admission ticket."""
        self.logger.info(f"Adding paid admission: {ticket_title}")
        
        expect(self.add_admission_button).to_be_visible()
        self.add_admission_button.click()
        
        expect(self.admission_type_paid).to_be_visible()
        self.admission_type_paid.click()
        
        expect(self.ticket_title).to_be_visible()
        self.ticket_title.fill(ticket_title)
        
        expect(self.ticket_price).to_be_visible()
        self.ticket_price.fill(price)
        
        expect(self.ticket_quantity).to_be_visible()
        self.ticket_quantity.fill(quantity)
        
        self.logger.info("Paid admission added")

    # === Form Navigation Methods ===
    
    def click_next(self) -> None:
        """Click next button to proceed to next step."""
        self.logger.info("Clicking Next button")
        expect(self.next_button).to_be_visible()
        expect(self.next_button).to_be_enabled()
        self.next_button.click()
        self.page.wait_for_timeout(1000)

    def click_previous(self) -> None:
        """Click previous button to go back to previous step."""
        self.logger.info("Clicking Previous button")
        expect(self.previous_button).to_be_visible()
        self.previous_button.click()
        self.page.wait_for_timeout(1000)

    def save_as_draft(self) -> None:
        """Save event as draft."""
        self.logger.info("Saving event as draft")
        expect(self.save_draft_button).to_be_visible()
        self.save_draft_button.click()
        expect(self.success_message).to_be_visible()

    def create_event(self) -> None:
        """Create/publish event."""
        self.logger.info("Creating event")
        expect(self.create_button).to_be_visible()
        expect(self.create_button).to_be_enabled()
        
        with self.page.expect_response(
            lambda r: "CreateEvent" in r.url or "PublishEvent" in r.url and r.ok
        ):
            self.create_button.click()
        
        expect(self.success_message).to_be_visible(timeout=10000)
        self.logger.info("Event created successfully")

    # === Verification Methods ===
    
    def is_on_step(self, step_number: int) -> bool:
        """Check if we're on a specific step."""
        self.logger.info(f"Checking if on step {step_number}")
        try:
            if step_number == 1:
                self.step_type_interaction.wait_for(state="visible", timeout=2000)
            elif step_number == 2:
                self.step_event_details.wait_for(state="visible", timeout=2000)
            elif step_number == 3:
                self.step_location_currency.wait_for(state="visible", timeout=2000)
            elif step_number == 4:
                self.step_date_duration.wait_for(state="visible", timeout=2000)
            elif step_number == 5:
                self.step_admission.wait_for(state="visible", timeout=2000)
            elif step_number == 6:
                self.step_summary.wait_for(state="visible", timeout=2000)
            return True
        except Exception:
            return False

    def is_event_creation_page_visible(self) -> bool:
        """Check if event creation page is visible."""
        self.logger.info("Checking if event creation page is visible")
        try:
            self.page_title.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return False

    # === Complete Event Creation Workflow ===
    
    def create_basic_event(self, event_data: dict) -> None:
        """
        Create a basic event with all required information.
        
        Args:
            event_data: Dictionary containing:
                - event_type: 'public' or 'private'
                - communication_type: 'notice-board' or 'full-chat-room'
                - name: str (event name)
                - description: str
                - category: str
                - venue_name: str
                - address: str
                - city: str
                - country: str
                - currency: str
                - start_date: str (YYYY-MM-DD)
                - start_time: str (HH:MM)
                - end_date: str (YYYY-MM-DD)
                - end_time: str (HH:MM)
                - admission_type: 'free' or 'paid'
                - ticket_title: str
                - ticket_price: str (if paid)
        """
        self.logger.info("Creating basic event")
        
        # Step 1: Type & Interaction
        self.select_event_type(event_data.get("event_type", "public"))
        self.select_communication_type(event_data.get("communication_type", "notice-board"))
        self.click_next()
        
        # Step 2: Event Details
        self.fill_event_name(event_data.get("name", "Test Event"))
        self.fill_event_description(event_data.get("description", "Test event description"))
        if "category" in event_data:
            self.select_event_category(event_data["category"])
        self.click_next()
        
        # Step 3: Location & Currency
        self.fill_venue_name(event_data.get("venue_name", "Test Venue"))
        self.fill_venue_address(event_data.get("address", "123 Main St"))
        if "city" in event_data:
            self.fill_venue_city(event_data["city"])
        if "country" in event_data:
            self.select_venue_country(event_data["country"])
        if "currency" in event_data:
            self.select_currency(event_data["currency"])
        self.click_next()
        
        # Step 4: Date & Duration
        self.fill_start_date(event_data.get("start_date", "2025-12-15"))
        self.fill_start_time(event_data.get("start_time", "18:00"))
        self.fill_end_date(event_data.get("end_date", "2025-12-15"))
        self.fill_end_time(event_data.get("end_time", "23:00"))
        self.click_next()
        
        # Step 5: Admission
        admission_type = event_data.get("admission_type", "free")
        if admission_type.lower() == "free":
            self.add_free_admission(event_data.get("ticket_title", "General Admission"))
        else:
            self.add_paid_admission(
                event_data.get("ticket_title", "Paid Ticket"),
                event_data.get("ticket_price", "50"),
                event_data.get("ticket_quantity", "100")
            )
        
        self.logger.info("Basic event details filled")
