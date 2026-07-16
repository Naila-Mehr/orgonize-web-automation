# """
# Organizer page object for business profile creation and management.
# """
#
# from playwright.async_api import Page
# from pages.base_page import BasePage
#
#
# class OrganizerPage(BasePage):
#     """Organizer/Business Profile creation page."""
#
#     def __init__(self, page: Page):
#         super().__init__(page)
#
#         # Profile Type Selection
#         self.promoter_option = page.get_by_test_id("profile-type-promoter")
#         self.venue_option = page.get_by_test_id("profile-type-venue")
#
#         # Basic Information
#         self.company_logo = page.get_by_test_id("company-logo-upload")
#         self.display_name = page.get_by_test_id("display-name")
#         self.legal_name = page.get_by_test_id("legal-name")
#         self.profile_type = page.get_by_test_id("profile-type-select")
#         self.country_select = page.get_by_test_id("country-select")
#         self.address = page.get_by_test_id("company-address")
#         self.registration_number = page.get_by_test_id("registration-number")
#         self.vat_number = page.get_by_test_id("vat-number")
#         self.profile_bio = page.get_by_test_id("profile-bio")
#
#         # Organizer Contact Information
#         self.organizer_name = page.get_by_test_id("organizer-name")
#         self.contact_number = page.get_by_test_id("organizer-contact-number")
#         self.website = page.get_by_test_id("organizer-website")
#         self.email = page.get_by_test_id("organizer-email")
#         self.email_confirm = page.get_by_test_id("organizer-email-confirm")
#         self.verify_email_button = page.get_by_role("button", name="Verify Email")
#
#         # Follower Contact Information
#         self.follower_contact = page.get_by_test_id("follower-contact-number")
#         self.follower_website = page.get_by_test_id("follower-website")
#         self.follower_email = page.get_by_test_id("follower-email")
#         self.follower_email_confirm = page.get_by_test_id("follower-email-confirm")
#
#         # Sponsors Section
#         self.sponsor_logo = page.get_by_test_id("sponsor-logo-upload")
#         self.sponsor_website = page.get_by_test_id("sponsor-website")
#         self.add_sponsor_button = page.get_by_role("button", name="Add Sponsor")
#
#         # Social Media Links
#         self.youtube_link = page.get_by_test_id("social-youtube")
#         self.linkedin_link = page.get_by_test_id("social-linkedin")
#         self.tiktok_link = page.get_by_test_id("social-tiktok")
#         self.spotify_link = page.get_by_test_id("social-spotify")
#         self.instagram_link = page.get_by_test_id("social-instagram")
#         self.facebook_link = page.get_by_test_id("social-facebook")
#         self.twitter_link = page.get_by_test_id("social-twitter")
#
#         # Terms of Service
#         self.terms_link = page.get_by_test_id("terms-link")
#         self.select_all_checkbox = page.get_by_test_id("select-all-checkbox")
#         self.agree_checkbox = page.get_by_test_id("agree-checkbox")
#         self.submit_button = page.get_by_role("button", name="Create Profile")
#
#     async def navigate_to_become_organizer(self) -> None:
#         """Navigate to become organizer page."""
#         self.logger.info("Navigating to become organizer page")
#         await self.navigate_to("http://localhost:3000/become-organizer")
#
#     async def select_profile_type(self, profile_type: str) -> None:
#         """
#         Select profile type.
#
#         Args:
#             profile_type: 'promoter' or 'venue'
#         """
#         self.logger.info(f"Selecting profile type: {profile_type}")
#         if profile_type.lower() == "promoter":
#             await self.promoter_option.click()
#         else:
#             await self.venue_option.click()
#
#     async def fill_display_name(self, name: str) -> None:
#         """Fill display name."""
#         self.logger.info(f"Filling display name: {name}")
#         await self.display_name.fill(name)
#
#     async def fill_legal_name(self, name: str) -> None:
#         """Fill legal name."""
#         self.logger.info(f"Filling legal name: {name}")
#         await self.legal_name.fill(name)
#
#     async def select_country(self, country: str) -> None:
#         """Select country."""
#         self.logger.info(f"Selecting country: {country}")
#         await self.country_select.click()
#         await self.page.get_by_role("option", name=country).click()
#
#     async def fill_address(self, address: str) -> None:
#         """Fill company address."""
#         self.logger.info(f"Filling address: {address}")
#         await self.address.fill(address)
#
#     async def fill_registration_number(self, number: str) -> None:
#         """Fill company registration number."""
#         self.logger.info(f"Filling registration number: {number}")
#         await self.registration_number.fill(number)
#
#     async def fill_vat_number(self, vat: str) -> None:
#         """Fill VAT number."""
#         self.logger.info(f"Filling VAT number: {vat}")
#         await self.vat_number.fill(vat)
#
#     async def fill_bio(self, bio: str) -> None:
#         """Fill profile bio."""
#         self.logger.info(f"Filling profile bio")
#         await self.profile_bio.fill(bio)
#
#     async def fill_organizer_name(self, name: str) -> None:
#         """Fill organizer name."""
#         self.logger.info(f"Filling organizer name: {name}")
#         await self.organizer_name.fill(name)
#
#     async def fill_contact_number(self, number: str) -> None:
#         """Fill organizer contact number."""
#         self.logger.info(f"Filling contact number: {number}")
#         await self.contact_number.fill(number)
#
#     async def fill_website(self, url: str) -> None:
#         """Fill website URL."""
#         self.logger.info(f"Filling website: {url}")
#         await self.website.fill(url)
#
#     async def fill_email(self, email: str) -> None:
#         """Fill organizer email."""
#         self.logger.info(f"Filling email: {email}")
#         await self.email.fill(email)
#
#     async def fill_email_confirm(self, email: str) -> None:
#         """Fill email confirmation."""
#         self.logger.info(f"Filling email confirmation: {email}")
#         await self.email_confirm.fill(email)
#
#     async def verify_email(self) -> None:
#         """Verify email with OTP."""
#         self.logger.info("Verifying email")
#         await self.verify_email_button.click()
#
#     async def add_social_media(self, platform: str, url: str) -> None:
#         """
#         Add social media link.
#
#         Args:
#             platform: 'youtube', 'linkedin', 'tiktok', 'spotify', 'instagram', 'facebook', 'twitter'
#             url: Social media URL
#         """
#         self.logger.info(f"Adding {platform} link: {url}")
#
#         platform_map = {
#             "youtube": self.youtube_link,
#             "linkedin": self.linkedin_link,
#             "tiktok": self.tiktok_link,
#             "spotify": self.spotify_link,
#             "instagram": self.instagram_link,
#             "facebook": self.facebook_link,
#             "twitter": self.twitter_link,
#         }
#
#         locator = platform_map.get(platform.lower())
#         if locator:
#             await locator.fill(url)
#
#     async def accept_terms(self) -> None:
#         """Accept terms of service."""
#         self.logger.info("Accepting terms of service")
#         await self.agree_checkbox.check()
#
#     async def select_all_options(self) -> None:
#         """Select all checkboxes."""
#         self.logger.info("Selecting all options")
#         await self.select_all_checkbox.check()
#
#     async def submit_profile(self) -> None:
#         """Submit business profile creation."""
#         self.logger.info("Submitting business profile")
#         await self.submit_button.click()
#
#     async def create_organizer_profile(self, profile_data: dict) -> None:
#         """
#         Create complete organizer profile.
#
#         Args:
#             profile_data: Dictionary with profile information
#                 - profile_type: str (promoter/venue)
#                 - display_name: str
#                 - legal_name: str (optional)
#                 - country: str
#                 - address: str
#                 - organizer_name: str
#                 - email: str
#                 - contact_number: str
#                 - website: str (optional)
#                 - bio: str (optional)
#         """
#         self.logger.info("Creating organizer profile")
#
#         await self.select_profile_type(profile_data.get("profile_type", "promoter"))
#         await self.fill_display_name(profile_data["display_name"])
#
#         if "legal_name" in profile_data:
#             await self.fill_legal_name(profile_data["legal_name"])
#
#         await self.select_country(profile_data.get("country", "Ireland"))
#         await self.fill_address(profile_data.get("address", "123 Main St"))
#
#         if "bio" in profile_data:
#             await self.fill_bio(profile_data["bio"])
#
#         await self.fill_organizer_name(profile_data["organizer_name"])
#         await self.fill_contact_number(profile_data.get("contact_number", "+353891234567"))
#         await self.fill_email(profile_data["email"])
#         await self.fill_email_confirm(profile_data["email"])
#
#         if "website" in profile_data:
#             await self.fill_website(profile_data["website"])
#
#         await self.accept_terms()
#
#         self.logger.info("Profile creation form filled")
#
#     async def is_profile_creation_page_visible(self) -> bool:
#         """Verify profile creation page is visible."""
#         self.logger.info("Verifying profile creation page")
#         return await self.is_visible(self.display_name)
