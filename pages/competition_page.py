# """
# Competition page object for competitions management.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class CompetitionPage(BasePage):
#     """Competition creation and management page."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Navigation
#         self.navigate_to_competitions = page.get_by_role("link", name="Competitions")
#         self.now_enter_button = page.get_by_role("button", name="Now ENTER Competition")
#
#         # Header Section
#         self.competitions_title = page.locator("h1:has-text('Competitions')")
#         self.hero_section = page.locator("[data-testid='competitions-hero']")
#
#         # QR Code & App Download
#         self.qr_code = page.locator("[data-testid='qr-code']")
#         self.google_play_link = page.get_by_role("link", name="Download from Google Play")
#         self.app_store_link = page.get_by_role("link", name="Download from Apple App Store")
#
#         # Competition Creation Section
#         self.create_competition_button = page.get_by_role("button", name="Create Competition")
#         self.competition_title = page.get_by_test_id("competition-title")
#         self.competition_description = page.get_by_test_id("competition-description")
#         self.competition_image = page.get_by_test_id("competition-image-upload")
#
#         # Competition Details
#         self.start_date = page.get_by_test_id("competition-start-date")
#         self.start_time = page.get_by_test_id("competition-start-time")
#         self.end_date = page.get_by_test_id("competition-end-date")
#         self.end_time = page.get_by_test_id("competition-end-time")
#         self.competition_category = page.get_by_test_id("competition-category")
#         self.entry_fee = page.get_by_test_id("entry-fee")
#         self.max_participants = page.get_by_test_id("max-participants")
#
#         # Prize Pool
#         self.prize_title = page.get_by_test_id("prize-title")
#         self.prize_amount = page.get_by_test_id("prize-amount")
#         self.add_prize_button = page.get_by_role("button", name="Add Prize")
#
#         # Rules & Terms
#         self.competition_rules = page.get_by_test_id("competition-rules")
#         self.competition_terms = page.get_by_test_id("competition-terms")
#
#         # Form Actions
#         self.create_button = page.get_by_role("button", name="Create Competition")
#         self.save_draft_button = page.get_by_role("button", name="Save as Draft")
#         self.cancel_button = page.get_by_role("button", name="Cancel")
#
#         # Competition List
#         self.competitions_list = page.locator("[data-testid='competitions-list'] >> li")
#         self.competition_item = page.locator("[data-testid='competition-item']")
#
#         # Competition Detail View
#         self.competition_detail_title = page.get_by_test_id("competition-detail-title")
#         self.join_competition_button = page.get_by_role("button", name="Join Competition")
#         self.share_button = page.get_by_role("button", name="Share")
#         self.participants_count = page.get_by_test_id("participants-count")
#         self.prizes_section = page.locator("[data-testid='prizes-section']")
#
#     async def navigate_to_competitions(self) -> None:
#         """Navigate to competitions page."""
#         self.logger.info("Navigating to competitions page")
#         await self.navigate_to("http://localhost:3000/competitions")
#
#     async def navigate_to_create_competition(self) -> None:
#         """Navigate to create competition page."""
#         self.logger.info("Navigating to create competition page")
#         await self.navigate_to("http://localhost:3000/organizer/competitions/create")
#
#     async def is_competitions_page_visible(self) -> bool:
#         """Verify competitions page is visible."""
#         self.logger.info("Verifying competitions page")
#         return await self.is_visible(self.hero_section)
#
#     async def fill_competition_title(self, title: str) -> None:
#         """Fill competition title."""
#         self.logger.info(f"Filling competition title: {title}")
#         await self.competition_title.fill(title)
#
#     async def fill_competition_description(self, description: str) -> None:
#         """Fill competition description."""
#         self.logger.info(f"Filling competition description")
#         await self.competition_description.fill(description)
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
#     async def select_category(self, category: str) -> None:
#         """Select competition category."""
#         self.logger.info(f"Selecting category: {category}")
#         await self.competition_category.click()
#         await self.page.get_by_role("option", name=category).click()
#
#     async def fill_entry_fee(self, fee: str) -> None:
#         """Fill entry fee."""
#         self.logger.info(f"Filling entry fee: {fee}")
#         await self.entry_fee.fill(fee)
#
#     async def fill_max_participants(self, max_count: str) -> None:
#         """Fill maximum participants."""
#         self.logger.info(f"Filling max participants: {max_count}")
#         await self.max_participants.fill(max_count)
#
#     async def add_prize(self, prize_data: dict) -> None:
#         """
#         Add prize to competition.
#
#         Args:
#             prize_data: Dictionary with prize details
#                 - title: str
#                 - amount: str
#         """
#         self.logger.info("Adding prize")
#         await self.add_prize_button.click()
#
#         if "title" in prize_data:
#             await self.prize_title.fill(prize_data["title"])
#         if "amount" in prize_data:
#             await self.prize_amount.fill(prize_data["amount"])
#
#     async def fill_competition_rules(self, rules: str) -> None:
#         """Fill competition rules."""
#         self.logger.info(f"Filling competition rules")
#         await self.competition_rules.fill(rules)
#
#     async def accept_terms(self) -> None:
#         """Accept competition terms."""
#         self.logger.info("Accepting competition terms")
#         await self.competition_terms.check()
#
#     async def create_competition(self) -> None:
#         """Create competition."""
#         self.logger.info("Creating competition")
#         await self.create_button.click()
#
#     async def save_as_draft(self) -> None:
#         """Save competition as draft."""
#         self.logger.info("Saving competition as draft")
#         await self.save_draft_button.click()
#
#     async def join_competition(self) -> None:
#         """Join competition."""
#         self.logger.info("Joining competition")
#         await self.join_competition_button.click()
#
#     async def share_competition(self) -> None:
#         """Share competition."""
#         self.logger.info("Sharing competition")
#         await self.share_button.click()
#
#     async def get_participants_count(self) -> str:
#         """Get competition participants count."""
#         self.logger.info("Getting participants count")
#         return await self.participants_count.text_content()
#
#     async def get_competitions_list_count(self) -> int:
#         """Get count of competitions in list."""
#         self.logger.info("Getting competitions list count")
#         return await self.competitions_list.count()
#
#     async def create_basic_competition(self, competition_data: dict) -> None:
#         """
#         Create competition with basic details.
#
#         Args:
#             competition_data: Dictionary with competition information
#                 - title: str
#                 - description: str
#                 - start_date: str
#                 - start_time: str
#                 - end_date: str
#                 - end_time: str
#                 - category: str
#                 - entry_fee: str (optional)
#                 - max_participants: str (optional)
#         """
#         self.logger.info("Creating basic competition")
#
#         await self.fill_competition_title(competition_data["title"])
#         await self.fill_competition_description(competition_data.get("description", "Test competition"))
#         await self.fill_start_date(competition_data.get("start_date", "01/01/2025"))
#         await self.fill_start_time(competition_data.get("start_time", "18:00"))
#         await self.fill_end_date(competition_data.get("end_date", "01/01/2025"))
#         await self.fill_end_time(competition_data.get("end_time", "23:00"))
#         await self.select_category(competition_data.get("category", "Music"))
#
#         if "entry_fee" in competition_data:
#             await self.fill_entry_fee(competition_data["entry_fee"])
#
#         if "max_participants" in competition_data:
#             await self.fill_max_participants(competition_data["max_participants"])
#
#         self.logger.info("Basic competition details filled")
