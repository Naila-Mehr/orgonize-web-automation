# """"
# Event detail page object for viewing and booking events.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class EventDetailPage(BasePage):
#     """Event detail page for viewing event information and booking tickets."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Event Header
#         self.event_title = page.get_by_test_id("event-title")
#         self.event_image = page.locator("[data-testid='event-image']")
#         self.event_date = page.get_by_test_id("event-date")
#         self.event_time = page.get_by_test_id("event-time")
#         self.event_venue = page.get_by_test_id("event-venue")
#         self.event_description = page.get_by_test_id("event-description")
#
#         # Actions
#         self.share_event_button = page.get_by_role("button", name="Share Event")
#         self.ticket_options_dropdown = page.get_by_test_id("ticket-options")
#
#         # Hosted By Section
#         self.hosted_by_section = page.locator("[data-testid='hosted-by']")
#         self.organizer_name = page.get_by_test_id("organizer-name")
#         self.follow_organizer_button = page.get_by_role("button", name="Follow Organizer")
#         self.contact_organizer_button = page.get_by_role("button", name="Contact Organizer")
#
#         # Ticket Options
#         self.ticket_options = page.locator("[data-testid='ticket-option']")
#         self.grab_guest_pass_button = page.get_by_role("button", name="Grab Guest Pass")
#
#         # Paid Ticket Flow
#         self.book_tickets_button = page.get_by_role("button", name="Book Tickets")
#         self.book_tickets_modal = page.locator("[data-testid='book-tickets-modal']")
#         self.ticket_quantity_selector = page.get_by_test_id("quantity-selector")
#         self.quantity_plus = page.locator("[data-testid='quantity-plus']")
#         self.quantity_minus = page.locator("[data-testid='quantity-minus']")
#         self.ticket_terms_checkbox = page.get_by_test_id("ticket-terms-checkbox")
#         self.checkout_button = page.get_by_role("button", name="Checkout")
#
#         # Payment Method
#         self.payment_method_selector = page.get_by_test_id("payment-method")
#
#         # Modal Close
#         self.close_modal_button = page.locator("[data-testid='close-modal']")
#         self.info_icon = page.locator("[data-testid='info-icon']")
#
#         # More Events Slider
#         self.more_events_slider = page.locator("[data-testid='more-events-slider']")
#         self.more_events_items = page.locator("[data-testid='more-events-item']")
#
#     async def navigate_to_event(self, event_id: str) -> None:
#         """Navigate to event detail page."""
#         self.logger.info(f"Navigating to event: {event_id}")
#         await self.navigate_to(f"http://localhost:3000/event/{event_id}")
#
#     async def is_event_detail_visible(self) -> bool:
#         """Verify event detail page is loaded."""
#         self.logger.info("Verifying event detail page visibility")
#         return await self.is_visible(self.event_title)
#
#     async def get_event_title(self) -> str:
#         """Get event title."""
#         self.logger.info("Getting event title")
#         return await self.event_title.text_content()
#
#     async def get_event_venue(self) -> str:
#         """Get event venue."""
#         self.logger.info("Getting event venue")
#         return await self.event_venue.text_content()
#
#     async def share_event(self) -> None:
#         """Share event."""
#         self.logger.info("Sharing event")
#         await self.share_event_button.click()
#
#     async def follow_organizer(self) -> None:
#         """Follow event organizer."""
#         self.logger.info("Following organizer")
#         await self.follow_organizer_button.click()
#
#     async def contact_organizer(self) -> None:
#         """Contact event organizer."""
#         self.logger.info("Contacting organizer")
#         await self.contact_organizer_button.click()
#
#     async def select_ticket_option(self, ticket_type: str) -> None:
#         """
#         Select ticket option.
#
#         Args:
#             ticket_type: Type of ticket to select
#         """
#         self.logger.info(f"Selecting ticket option: {ticket_type}")
#         await self.ticket_options_dropdown.click()
#         await self.page.get_by_role("option", name=ticket_type).click()
#
#     async def grab_guest_pass(self) -> None:
#         """Grab guest pass (free entry)."""
#         self.logger.info("Grabbing guest pass")
#         await self.grab_guest_pass_button.click()
#
#     async def open_book_tickets_modal(self) -> None:
#         """Open book tickets modal."""
#         self.logger.info("Opening book tickets modal")
#         await self.book_tickets_button.click()
#         await self.page.wait_for_selector("[data-testid='book-tickets-modal']")
#
#     async def set_ticket_quantity(self, quantity: int) -> None:
#         """
#         Set ticket quantity.
#
#         Args:
#             quantity: Number of tickets to book
#         """
#         self.logger.info(f"Setting ticket quantity: {quantity}")
#         current_qty = int(await self.ticket_quantity_selector.input_value() or "1")
#
#         while current_qty < quantity:
#             await self.quantity_plus.click()
#             current_qty += 1
#
#         while current_qty > quantity:
#             await self.quantity_minus.click()
#             current_qty -= 1
#
#     async def accept_ticket_terms(self) -> None:
#         """Accept ticket terms and conditions."""
#         self.logger.info("Accepting ticket terms")
#         await self.ticket_terms_checkbox.check()
#
#     async def select_payment_method(self, payment_method: str) -> None:
#         """
#         Select payment method.
#
#         Args:
#             payment_method: Payment method to use
#         """
#         self.logger.info(f"Selecting payment method: {payment_method}")
#         await self.payment_method_selector.click()
#         await self.page.get_by_role("option", name=payment_method).click()
#
#     async def proceed_to_checkout(self) -> None:
#         """Proceed to checkout."""
#         self.logger.info("Proceeding to checkout")
#         await self.checkout_button.click()
#
#     async def close_modal(self) -> None:
#         """Close modal."""
#         self.logger.info("Closing modal")
#         await self.close_modal_button.click()
#
#     async def book_paid_tickets(self, quantity: int) -> None:
#         """
#         Complete paid ticket booking flow.
#
#         Args:
#             quantity: Number of tickets to book
#         """
#         self.logger.info(f"Booking {quantity} paid tickets")
#         await self.open_book_tickets_modal()
#         await self.set_ticket_quantity(quantity)
#         await self.accept_ticket_terms()
#         await self.select_payment_method("Credit Card")
#         await self.proceed_to_checkout()
#
#     async def get_more_events_count(self) -> int:
#         """Get count of more events in slider."""
#         self.logger.info("Getting more events count")
#         return await self.more_events_items.count()
#
#     async def view_info(self) -> None:
#         """View event information."""
#         self.logger.info("Viewing event information")
#         await self.info_icon.click()
