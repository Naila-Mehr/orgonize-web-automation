# """
# Home/Guest page object for unauthenticated users.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class HomePage(BasePage):
#     """Home page for guest users (unauthenticated)."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Header Navigation
#         self.logo = page.get_by_test_id("logo")
#         self.search_button = page.get_by_test_id("search-button")
#         self.login_signup_button = page.get_by_role("button", name="Login / Signup")
#         self.get_app_button = page.get_by_role("link", name="Get App")
#         self.events_link = page.get_by_role("link", name="Events")
#         self.competitions_link = page.get_by_role("link", name="Competitions")
#         self.promoters_link = page.get_by_role("link", name="Promoters & Venues")
#
#         # Search functionality
#         self.search_input = page.get_by_test_id("search-events")
#         self.search_results = page.locator("[data-testid='search-results']")
#         self.view_more_button = page.get_by_role("button", name="View More")
#
#         # Discover Events Section
#         self.discover_events_section = page.locator("[data-testid='discover-events']")
#         self.event_slider = page.locator("[data-testid='event-slider']")
#         self.event_slider_items = page.locator("[data-testid='event-slider-item']")
#
#         # All Events Section
#         self.all_events_section = page.locator("[data-testid='all-events']")
#         self.filter_by_date = page.get_by_test_id("filter-date")
#         self.filter_by_price = page.get_by_test_id("filter-price")
#         self.event_listing = page.locator("[data-testid='event-listing']")
#         self.event_items = page.locator("[data-testid='event-item']")
#
#         # Footer
#         self.footer_section = page.locator("[data-testid='footer']")
#         self.social_media_links = page.locator("[data-testid='social-links']")
#         self.footer_navigation = page.locator("[data-testid='footer-nav']")
#         self.footer_info_links = page.locator("[data-testid='footer-info']")
#
#         # App Download
#         self.qr_code = page.locator("[data-testid='qr-code']")
#         self.google_play_link = page.get_by_role("link", name="Download from Google Play")
#         self.app_store_link = page.get_by_role("link", name="Download from Apple App Store")
#
#     async def navigate_to_home(self) -> None:
#         """Navigate to home page."""
#         self.logger.info("Navigating to home page")
#         await self.navigate_to("http://localhost:3000")
#
#     async def search_events(self, search_term: str) -> None:
#         """Search for events."""
#         self.logger.info(f"Searching for events: {search_term}")
#         await self.search_input.fill(search_term)
#         await self.search_input.press("Enter")
#
#     async def is_home_page_visible(self) -> bool:
#         """Verify home page is loaded."""
#         self.logger.info("Verifying home page visibility")
#         return await self.is_visible(self.discover_events_section)
#
#     async def get_discover_events_count(self) -> int:
#         """Get count of discover events."""
#         self.logger.info("Getting discover events count")
#         return await self.event_slider_items.count()
#
#     async def get_all_events_count(self) -> int:
#         """Get count of all events."""
#         self.logger.info("Getting all events count")
#         return await self.event_items.count()
#
#     async def click_event(self, index: int = 0) -> None:
#         """Click on event at index."""
#         self.logger.info(f"Clicking event at index: {index}")
#         await self.event_items.nth(index).click()
#
#     async def filter_events_by_date(self, date_range: str) -> None:
#         """Filter events by date."""
#         self.logger.info(f"Filtering events by date: {date_range}")
#         await self.filter_by_date.click()
#         await self.page.get_by_role("option", name=date_range).click()
#
#     async def filter_events_by_price(self, price_range: str) -> None:
#         """Filter events by price."""
#         self.logger.info(f"Filtering events by price: {price_range}")
#         await self.filter_by_price.click()
#         await self.page.get_by_role("option", name=price_range).click()
#
#     async def navigate_to_events(self) -> None:
#         """Navigate to events page."""
#         self.logger.info("Navigating to events page")
#         await self.events_link.click()
#
#     async def navigate_to_competitions(self) -> None:
#         """Navigate to competitions page."""
#         self.logger.info("Navigating to competitions page")
#         await self.competitions_link.click()
#
#     async def navigate_to_promoters(self) -> None:
#         """Navigate to promoters & venues page."""
#         self.logger.info("Navigating to promoters & venues page")
#         await self.promoters_link.click()
#
#     async def verify_footer_visible(self) -> bool:
#         """Verify footer is visible."""
#         self.logger.info("Verifying footer visibility")
#         return await self.is_visible(self.footer_section)
#
#     async def get_social_media_links_count(self) -> int:
#         """Get count of social media links."""
#         self.logger.info("Getting social media links count")
#         return await self.social_media_links.count()
#
#     async def get_events_slider_count(self) -> int:
#         """Get count of event slider items."""
#         self.logger.info("Getting event slider count")
#         return await self.event_slider_items.count()
