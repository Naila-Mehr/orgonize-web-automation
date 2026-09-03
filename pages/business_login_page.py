import re
import time
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class BusinessLoginPage(BasePage):
    def __init__(self, page: Page):
        # Passes the page instance to the BasePage parent class
        super().__init__(page)

        # --- Business login Locators ---
        self.user_avatar_button = page.locator('button:has(img[alt*="Avatar"])')
        self.switch_accounts_menu = page.get_by_text("Switch Accounts")
        self.business = page.get_by_text("Aesthetic", exact=True)
        self.dashboard_title = page.get_by_text("Global Overview", exact=True)
        self.go_to_dashboard_option = page.get_by_text("Go to Dashboard")

    def select_business(self):
        # 1. Open account menu
        self.logger.info("Opening Avatar dropdown")
        self.user_avatar_button.click()

        # 2. Click "Switch Accounts"
        self.logger.info("Click Switch Accounts")
        self.switch_accounts_menu.click()

        # 3. Click the business without trapping the network call
        self.logger.info("Clicking business and letting Angular handle state internally")
        expect(self.business).to_be_visible()
        with self.page.expect_response(
                lambda r: "GetEventsDashboardListing" in r.url and r.status == 200
        ):
            self.business.click()



        # 4. Wait for Angular's router to catch up and change the URL path
        # self.logger.info("Polling URL for dashboard redirect...")
        # self.page.wait_for_url(re.compile(r".*/dashboard"), timeout=20000)

        # 5. Assert on the dashboard visual element to confirm everything fully rendered
        self.logger.info("Verifying Dashboard title visibility")
        expect(self.dashboard_title).to_be_visible()