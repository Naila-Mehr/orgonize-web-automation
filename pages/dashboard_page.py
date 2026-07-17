# """
# Dashboard page object for logged-in users and organizers.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class DashboardPage(BasePage):
#     """Dashboard page for organizers."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Global Overview Section
#         self.currency_selector = page.get_by_test_id("currency-selector")
#         self.current_revenue = page.get_by_test_id("current-revenue")
#         self.live_events_count = page.get_by_test_id("live-events")
#         self.active_competitions_count = page.get_by_test_id("active-competitions")
#         self.total_followers = page.get_by_test_id("total-followers")
#         self.date_filter = page.get_by_test_id("date-filter")
#
#         # Modules
#         self.events_module = page.locator("[data-testid='events-module']")
#         self.events_create_button = page.get_by_role("button", name="Create Event")
#         self.events_empty_state = page.locator("text=Let's create your first event")
#
#         self.competitions_module = page.locator("[data-testid='competitions-module']")
#         self.competitions_create_button = page.get_by_role("button", name="Create Competition")
#         self.competitions_empty_state = page.locator("text=Let's create your first competition")
#
#         self.newsfeed_module = page.locator("[data-testid='newsfeed-module']")
#         self.newsfeed_empty_state = page.locator("text=Get started")
#
#         # Financial Reports
#         self.financial_reports_module = page.locator("[data-testid='financial-reports']")
#         self.search_reports = page.get_by_test_id("search-reports")
#         self.reports_date_filter = page.get_by_test_id("reports-date-filter")
#
#         # Followers
#         self.followers_module = page.locator("[data-testid='followers-module']")
#         self.followers_list = page.locator("[data-testid='followers-list'] >> li")
#         self.search_followers = page.get_by_test_id("search-followers")
#         self.export_csv_button = page.get_by_role("button", name="Export as CSV")
#         self.export_pdf_button = page.get_by_role("button", name="Export as PDF")
#
#         # Help & Support
#         self.help_module = page.locator("[data-testid='help-module']")
#         self.faq_search = page.get_by_test_id("faq-search")
#         self.faq_categories = page.locator("[data-testid='faq-category']")
#         self.contact_support_button = page.get_by_role("button", name="Contact Support")
#
#     async def navigate_to_dashboard(self) -> None:
#         """Navigate to organizer dashboard."""
#         self.logger.info("Navigating to dashboard")
#         await self.navigate_to("http://localhost:3000/organizer/dashboard")
#
#     async def is_dashboard_visible(self) -> bool:
#         """Verify dashboard is loaded."""
#         self.logger.info("Verifying dashboard visibility")
#         return await self.is_visible(self.currency_selector)
#
#     async def is_new_business_state(self) -> bool:
#         """Verify dashboard shows new business (empty state)."""
#         self.logger.info("Checking if dashboard is in new business state")
#         events_empty = await self.is_visible(self.events_empty_state)
#         competitions_empty = await self.is_visible(self.competitions_empty_state)
#         return events_empty and competitions_empty
#
#     async def get_current_revenue(self) -> str:
#         """Get current revenue value."""
#         self.logger.info("Getting current revenue")
#         return await self.current_revenue.text_content()
#
#     async def get_live_events_count(self) -> str:
#         """Get live events count."""
#         self.logger.info("Getting live events count")
#         return await self.live_events_count.text_content()
#
#     async def get_followers_count(self) -> str:
#         """Get total followers count."""
#         self.logger.info("Getting followers count")
#         return await self.total_followers.text_content()
#
#     async def select_currency(self, currency: str) -> None:
#         """
#         Select currency from dropdown.
#
#         Args:
#             currency: Currency code (EUR, GBP, USD, PKR)
#         """
#         self.logger.info(f"Selecting currency: {currency}")
#         await self.currency_selector.click()
#         await self.page.get_by_role("option", name=currency).click()
#
#     async def set_date_filter(self, date_range: str) -> None:
#         """
#         Set date filter.
#
#         Args:
#             date_range: 'all-time', 'last-week', 'last-month', or 'custom'
#         """
#         self.logger.info(f"Setting date filter: {date_range}")
#         await self.date_filter.click()
#         await self.page.get_by_role("option", name=date_range).click()
#
#     async def navigate_to_create_event(self) -> None:
#         """Click create event button."""
#         self.logger.info("Navigating to create event")
#         await self.events_create_button.click()
#
#     async def navigate_to_create_competition(self) -> None:
#         """Click create competition button."""
#         self.logger.info("Navigating to create competition")
#         await self.competitions_create_button.click()
#
#     async def search_followers(self, search_text: str) -> None:
#         """Search followers by name."""
#         self.logger.info(f"Searching followers: {search_text}")
#         await self.search_followers.fill(search_text)
#
#     async def export_followers_as_csv(self) -> None:
#         """Export followers as CSV."""
#         self.logger.info("Exporting followers as CSV")
#         await self.export_csv_button.click()
#
#     async def export_followers_as_pdf(self) -> None:
#         """Export followers as PDF."""
#         self.logger.info("Exporting followers as PDF")
#         await self.export_pdf_button.click()
#
#     async def get_followers_list_count(self) -> int:
#         """Get count of followers in list."""
#         self.logger.info("Getting followers list count")
#         return await self.followers_list.count()
#
#     async def search_faq(self, search_text: str) -> None:
#         """Search FAQs."""
#         self.logger.info(f"Searching FAQ: {search_text}")
#         await self.faq_search.fill(search_text)
#
#     async def get_faq_categories(self) -> list:
#         """Get available FAQ categories."""
#         self.logger.info("Getting FAQ categories")
#         count = await self.faq_categories.count()
#         categories = []
#         for i in range(count):
#             text = await self.faq_categories.nth(i).text_content()
#             categories.append(text)
#         return categories
#
#     async def open_contact_support(self) -> None:
#         """Open contact support dialog."""
#         self.logger.info("Opening contact support")
#         await self.contact_support_button.click()
