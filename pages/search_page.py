# """
# Search page object for event and host searching.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class SearchPage(BasePage):
#     """Search page for searching events, hosts, and types."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Search Elements
#         self.search_input = page.get_by_test_id("search-input")
#         self.search_button = page.get_by_role("button", name="Search")
#         self.search_filters = page.locator("[data-testid='search-filters']")
#
#         # Search Tabs
#         self.events_tab = page.get_by_role("tab", name="Events")
#         self.hosts_tab = page.get_by_role("tab", name="Hosts")
#         self.types_tab = page.get_by_role("tab", name="Types")
#
#         # Search Results
#         self.search_results = page.locator("[data-testid='search-results']")
#         self.result_items = page.locator("[data-testid='result-item']")
#         self.view_more_button = page.get_by_role("button", name="View More")
#
#         # Filters
#         self.filter_by_date = page.get_by_test_id("filter-date")
#         self.filter_by_price = page.get_by_test_id("filter-price")
#         self.filter_by_category = page.get_by_test_id("filter-category")
#         self.filter_by_location = page.get_by_test_id("filter-location")
#
#         # Event Listing from Search Results
#         self.event_listing = page.locator("[data-testid='event-listing']")
#         self.event_items = page.locator("[data-testid='event-item']")
#
#         # Result Details
#         self.result_title = page.get_by_test_id("result-title")
#         self.result_date = page.get_by_test_id("result-date")
#         self.result_location = page.get_by_test_id("result-location")
#         self.result_price = page.get_by_test_id("result-price")
#
#     async def navigate_to_search(self) -> None:
#         """Navigate to search page."""
#         self.logger.info("Navigating to search page")
#         await self.navigate_to("http://localhost:3000/search")
#
#     async def search(self, query: str) -> None:
#         """
#         Perform search.
#
#         Args:
#             query: Search query term
#         """
#         self.logger.info(f"Searching for: {query}")
#         await self.search_input.fill(query)
#         await self.search_button.click()
#
#     async def is_search_page_visible(self) -> bool:
#         """Verify search page is loaded."""
#         self.logger.info("Verifying search page visibility")
#         return await self.is_visible(self.search_input)
#
#     async def search_events(self, query: str) -> None:
#         """Search for events."""
#         self.logger.info(f"Searching events: {query}")
#         await self.events_tab.click()
#         await self.search(query)
#
#     async def search_hosts(self, query: str) -> None:
#         """Search for hosts/organizers."""
#         self.logger.info(f"Searching hosts: {query}")
#         await self.hosts_tab.click()
#         await self.search(query)
#
#     async def search_types(self, query: str) -> None:
#         """Search for event types."""
#         self.logger.info(f"Searching types: {query}")
#         await self.types_tab.click()
#         await self.search(query)
#
#     async def get_search_results_count(self) -> int:
#         """Get count of search results."""
#         self.logger.info("Getting search results count")
#         return await self.result_items.count()
#
#     async def filter_results_by_date(self, date_range: str) -> None:
#         """Filter search results by date."""
#         self.logger.info(f"Filtering by date: {date_range}")
#         await self.filter_by_date.click()
#         await self.page.get_by_role("option", name=date_range).click()
#
#     async def filter_results_by_price(self, price_range: str) -> None:
#         """Filter search results by price."""
#         self.logger.info(f"Filtering by price: {price_range}")
#         await self.filter_by_price.click()
#         await self.page.get_by_role("option", name=price_range).click()
#
#     async def filter_results_by_category(self, category: str) -> None:
#         """Filter search results by category."""
#         self.logger.info(f"Filtering by category: {category}")
#         await self.filter_by_category.click()
#         await self.page.get_by_role("option", name=category).click()
#
#     async def filter_results_by_location(self, location: str) -> None:
#         """Filter search results by location."""
#         self.logger.info(f"Filtering by location: {location}")
#         await self.filter_by_location.click()
#         await self.page.get_by_role("option", name=location).click()
#
#     async def click_result(self, index: int = 0) -> None:
#         """Click on search result at index."""
#         self.logger.info(f"Clicking result at index: {index}")
#         await self.result_items.nth(index).click()
#
#     async def view_more_results(self) -> None:
#         """Click view more to see more results."""
#         self.logger.info("Viewing more results")
#         await self.view_more_button.click()
#
#     async def get_event_results_count(self) -> int:
#         """Get count of event items in results."""
#         self.logger.info("Getting event results count")
#         return await self.event_items.count()
#
#     async def verify_search_results_visible(self) -> bool:
#         """Verify search results are visible."""
#         self.logger.info("Verifying search results visibility")
#         return await self.is_visible(self.search_results)
