from pom.base_page import BasePage


class CheckoutPage(BasePage):
    ADDRESS_FIELD = "textarea[name='address']"
    PLACE_ORDER_BTN = "button:has-text('Place Order')"

    def validate_address_and_order(self, expected_address: str):
        address_input = self.page.locator(self.ADDRESS_FIELD)
        address_input.wait_for(state="visible", timeout=10000)
        actual_address = address_input.input_value()
        assert expected_address in actual_address, (
            f"Expected '{expected_address}' in address '{actual_address}'"
        )
        self.click(self.PLACE_ORDER_BTN)
