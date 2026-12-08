import logging

from playwright.sync_api import Error as PlaywrightError

from pom.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    DETECT_LOCATION_BTN = "button:has-text('Detect my location'), button.btn-location"
    CLOSE_LOCATION_MODAL = "button[aria-label='Close'], .close-modal"
    LOGIN_TRIGGER_BTN = "button:has-text('Login'), a[href*='login'], .header-login"
    PHONE_INPUT = "input[type='tel'], input[placeholder*='phone']"
    OTP_INPUT = "input[placeholder*='OTP'], input[placeholder*='Enter OTP'], input[type='number']"
    VERIFY_BUTTON = "button:has-text('Verify'), button:has-text('Send OTP'), button[type='submit']"

    def handle_location_gate_if_present(self):
        """Dismiss the location modal if it blocks the page."""
        try:
            location_button = self.page.locator(self.DETECT_LOCATION_BTN).first
            if location_button.is_visible(timeout=5000):
                location_button.click()
                self.page.wait_for_timeout(1500)
        except PlaywrightError:
            logger.debug("Location modal did not block interaction; continuing.", exc_info=True)

    def login_with_otp_bypass(self, phone: str, test_otp: str):
        """Complete the login flow with a mocked OTP scenario."""
        self.handle_location_gate_if_present()

        try:
            login_trigger = self.page.locator(self.LOGIN_TRIGGER_BTN).first
            if login_trigger.is_visible(timeout=3000):
                login_trigger.click()
        except PlaywrightError:
            logger.debug("Login trigger is already visible or unavailable; continuing.", exc_info=True)

        self.fill(self.PHONE_INPUT, phone)
        self.click(self.VERIFY_BUTTON)

        self.fill(self.OTP_INPUT, test_otp)
        self.click(self.VERIFY_BUTTON)
