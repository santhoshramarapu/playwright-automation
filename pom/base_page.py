from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")

    def get_title(self):
        return self.page.title()

    def get_url(self):
        return self.page.url

    def wait_for_visible(self, selector: str, timeout: int = 15000):
        locator = self.page.locator(selector)
        locator.wait_for(state="visible", timeout=timeout)
        return locator

    def click(self, selector: str, timeout: int = 15000):
        locator = self.wait_for_visible(selector, timeout)
        locator.click()

    def fill(self, selector: str, value: str, timeout: int = 15000):
        locator = self.wait_for_visible(selector, timeout)
        locator.fill(value)

    def click_element(self, selector: str, timeout: int = 15000):
        self.click(selector, timeout=timeout)

    def enter_text(self, selector: str, text: str, timeout: int = 15000):
        self.fill(selector, text, timeout=timeout)

    def get_element_text(self, selector: str) -> str:
        locator = self.page.locator(selector).first
        text = locator.text_content()
        return text.strip() if text else ""
