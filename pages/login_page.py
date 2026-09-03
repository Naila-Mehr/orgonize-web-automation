"""
Login page object for guest/user authentication.
"""

import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils import TEST_DATA
from utils.config import BASE_URL


class LoginPage(BasePage):
    """Login page for Orgonize application."""

    def __init__(self, page: Page):
        super().__init__(page)

        # Test Data
        self.phone_number = TEST_DATA.get("phone")
        self.code = TEST_DATA.get("valid_OTP")


        # Login page locators
        self.guest_avatar = page.locator('[data-testid="nav-user-avatar-guest"]')
        self.login_popup = page.get_by_text("Login/Signup")
        self.user_avatar = page.get_by_role("button", name="User Avatar")

        self.country_picker = page.get_by_test_id("country-picker-button")
        self.country_search_input = page.locator('[data-testid="country-search-input"]')

        self.country_option = page.get_by_role(
            "option",
            name=re.compile(r"Pakistan", re.I),
        )

        self.PHONE_INPUT =page.locator("[formcontrolname='PhoneNumber']")

        self.STAY_LOGGED_IN_CHECKBOX = page.get_by_role(
            "checkbox" , name = "Stay Logged In"
        )

        self.LOGIN_SIGNUP_BTN = page.get_by_role("button", name="Log In/ Sign Up")

        self.SUCCESS_SNACKBAR = page.get_by_text(
            "Logged in successfully",
            exact=True
        )
        self.HERO_TITLE = page.get_by_text(
            "Supercharge Your Social Life.",
            exact=True
        )

        # OTP Input fields
        self.OTP_FIRST_DIGIT = page.locator("#firstDigit")
        self.OTP_SECOND_DIGIT = page.locator("#secondDigit")
        self.OTP_THIRD_DIGIT = page.locator("#thirdDigit")
        self.OTP_FOURTH_DIGIT = page.locator("#fourthDigit")
        self.OTP_FIFTH_DIGIT = page.locator("#fifthDigit")
        self.OTP_SIXTH_DIGIT = page.locator("#sixthDigit")


    def navigate(self) -> None:
        """Navigate to application home."""
        self.navigate_to(BASE_URL)
        expect(self.HERO_TITLE).to_be_visible(timeout = 60000)


    def open_avatar_dropdown(self) -> None:
        """Open avatar dropdown."""
        self.logger.info("Opening Avatar dropdown")

        self.guest_avatar.wait_for(
            state="visible"
        )

        self.guest_avatar.click(delay = 500)

    def select_pakistan_country_code(self, country: str = "Pakistan") -> None:
        """Select Pakistan country code."""
        self.logger.info("Selecting Pakistan as country code")

        current_value = self.PHONE_INPUT.input_value()
        if current_value.startswith("+92"):
            self.logger.info("Pakistan code already selected")
            return

        expect(self.country_picker).to_be_visible()
        self.country_picker.click()

        if self.country_search_input and self.country_search_input.is_visible():
            self.country_search_input.fill(country)
            self.country_search_input.press("Enter")

        expect(self.country_option).to_be_visible(timeout=10000)
        self.country_option.click()

        expect(self.PHONE_INPUT).to_have_value(
            re.compile(r"^\+92"),
            timeout=10000,
        )

    def enter_phone_number(self):
        self.logger.info(f"Appending phone number: {self.phone_number}")

        # expect(self.PHONE_INPUT).to_have_value("+92")
        # expect(self.PHONE_INPUT).to_be_editable()
        #
        # self.PHONE_INPUT.click()
        # self.PHONE_INPUT.press("ArrowRight")
        # self.PHONE_INPUT.press("ArrowRight")
        # self.PHONE_INPUT.type(self.phone_number, delay=80)

        # self.PHONE_INPUT.press_sequentially(
        #     self.phone_number,
        #     delay=70
        # )
        self.PHONE_INPUT.click()

        last_value = None

        while True:
            current_value = self.PHONE_INPUT.input_value()

            if current_value == last_value:
                break

            last_value = current_value
            self.page.wait_for_timeout(100)

        self.PHONE_INPUT.press("End")
        self.page.keyboard.type(self.phone_number, delay=50)

        expect(self.PHONE_INPUT).to_have_value(f"+92{self.phone_number}")


    def toggle_stay_logged_in(self, check: bool = True) -> None:
        """Toggle stay logged in checkbox."""

        self.logger.info(
            f"Setting 'Stay Logged In' checkbox to: {check}"
        )

        if check:
            self.STAY_LOGGED_IN_CHECKBOX.check()
        else:
            self.STAY_LOGGED_IN_CHECKBOX.uncheck()


    def click_login_submit(self) -> None:
        """Click login/signup button."""

        self.logger.info(
            "Clicking Log In / Sign Up submission button"
        )
        expected_number = f"+92{self.phone_number}"

        expect(self.PHONE_INPUT).to_have_value(expected_number)
        # with self.page.expect_response(
        #         lambda r: "SendOtp" in r.url and r.status == 200
        # ):
        self.LOGIN_SIGNUP_BTN.click()

        # self.LOGIN_SIGNUP_BTN.click()

    def submit_otp_code(self) -> None:
        """Submit 6 digit OTP code using realistic sequential keystrokes."""

        if len(self.code) != 6:
            raise ValueError(
                "OTP code must be exactly 6 characters long"
            )

        self.logger.info(
            "Submitting 6-digit OTP code sequentially"
        )

        # 1. Clear the first input and focus it
        self.OTP_FIRST_DIGIT.click()

        # 2. Type the entire code naturally with a brief artificial delay (50-100ms)
        # This allows Angular's event listeners to register the input and jump focus
        self.OTP_FIRST_DIGIT.press_sequentially(self.code, delay=100)
    def verify_login_success_snackbar(self) -> None:
        """Verify login success snackbar."""

        self.logger.info(
            "Verifying 'logged in successfully' snackbar appearance."
        )
        self.page.get_by_role("dialog").wait_for(state="hidden")

        expect(self.SUCCESS_SNACKBAR).to_be_visible()


    def complete_login_workflow( self) -> None:
        """Execute complete login workflow."""

        self.open_avatar_dropdown()
        self.select_pakistan_country_code("pakistan")
        self.enter_phone_number()
        self.toggle_stay_logged_in( check=True)
        self.click_login_submit()
        self.submit_otp_code()
        self.verify_login_success_snackbar()
    
        # Pass the element locator inside expect, not just the string!



    # def fill_phone_number(self, phone: str = None) -> None:
    #     """Fill phone number field (combines country code + number)."""
    #     number = phone or self.valid_phone
    #     self.logger.info(f"Filling phone number: {number}")
    #     self.phone_input.click()
    #     self.phone_input.fill(number)
    #
    # def check_stay_logged_in(self) -> None:
    #     """Check stay logged in checkbox."""
    #     self.logger.info("Checking stay logged in checkbox")
    #     self.stay_logged_checkbox.check()
    #
    # def submit_login(self) -> None:
    #     """Submit login form."""
    #     self.logger.info("Submitting login form")
    #     self.submit_button.click()
    #
    # def fill_otp(self, digit: str = "1") -> None:
    #     """Fill the first OTP digit."""
    #     self.logger.info(f"Filling OTP first digit with: {digit}")
    #     self.otp_first_digit.fill(digit)
    #
    # def login_with_phone(self, phone: str = None, stay_logged: bool = False) -> None:
    #     """
    #     Complete login flow with phone number up to the OTP stage.
    #
    #     Args:
    #         phone: Phone number to use (including country code)
    #         stay_logged: Whether to check stay logged in checkbox
    #     """
    #     self.logger.info("Starting login flow")
    #     self.click_login_button()
    #     self.fill_phone_number(phone)
    #     # if stay_logged:
    #     #     await self.check_stay_logged_in()
    #     self.submit_login()
    #
    #     # Automatically trigger the OTP digit from codegen
    #     self.fill_otp("1")
    #
    #     self.logger.info("Login flow completed")
    #
    # # async def verify_modal_visible(self) -> bool:
    #     """Verify login modal is visible."""
    #     self.logger.info("Verifying login modal visibility")
    #     return await self.is_visible(self.modal)

    # async def verify_error_message(self, expected_text: str) -> bool:
    #     """Verify error message is displayed."""
    #     self.logger.info(f"Verifying error message: {expected_text}")
    #     await expect(self.error_message).to_contain_text(expected_text)
    #     return True

    # async def close_modal(self) -> None:
    #     """Close login modal."""
    #     self.logger.info("Closing login modal")
    #     await self.close_modal_button.click()

    # async def verify_legal_links_present(self) -> bool:
    #     """Verify all legal links are present."""
    #     self.logger.info("Verifying legal links")
    #     terms_visible = await self.is_visible(self.terms_link)
    #     privacy_visible = await self.is_visible(self.privacy_link)
    #     contact_visible = await self.is_visible(self.contact_link)
    #     return terms_visible and privacy_visible and contact_visible

    # async def login_with_invalid_phone(self, invalid_phone: str) -> None:
    #     """Test login with invalid phone number."""
    #     self.logger.info(f"Testing login with invalid phone: {invalid_phone}")
    #     await self.click_login_button()
    #     await self.fill_phone_number(invalid_phone)
    #     await self.submit_login()