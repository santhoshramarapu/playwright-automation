from pom.base_page import BasePage


class CartPage(BasePage):
    OPEN_CART_TRIGGER = "[data-testid='cart-trigger-button']"
    CART_ITEMS_CONTAINER = ".cart-items-list"
    INDIVIDUAL_ITEM_PRICE = ".item-price-display"
    DELIVERY_CHARGES = ".delivery-charge-amount"
    GRAND_TOTAL_PRICE = ".grand-total-amount"
    PROCEED_TO_CHECKOUT_BTN = "button:has-text('Proceed to Pay'), button:has-text('Checkout')"

    def open_cart_drawer(self):
        """Open the cart drawer and wait for items to appear."""
        if self.page.locator(self.OPEN_CART_TRIGGER).count():
            self.click(self.OPEN_CART_TRIGGER)
        self.page.wait_for_selector(self.CART_ITEMS_CONTAINER, state="visible", timeout=5000)

    def get_item_price_by_index(self, index: int = 0) -> float:
        selector = f"{self.INDIVIDUAL_ITEM_PRICE} >> nth={index}"
        raw_price = self.get_element_text(selector)
        return self._clean_price_string(raw_price)

    def get_delivery_fee(self) -> float:
        raw_fee = self.get_element_text(self.DELIVERY_CHARGES)
        if not raw_fee or "free" in raw_fee.lower():
            return 0.0
        return self._clean_price_string(raw_fee)

    def get_grand_total(self) -> float:
        raw_total = self.get_element_text(self.GRAND_TOTAL_PRICE)
        return self._clean_price_string(raw_total)

    def click_proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT_BTN)

    def verify_totals_and_proceed(self) -> float:
        """Open the cart, confirm totals are valid, and proceed to checkout."""
        self.open_cart_drawer()
        item_price = self.get_item_price_by_index(0)
        grand_total = self.get_grand_total()
        assert item_price > 0, "Item price should be greater than zero."
        assert grand_total > 0, "Grand total should be greater than zero."
        self.click_proceed_to_checkout()
        return grand_total

    def _clean_price_string(self, price_str: str) -> float:
        clean_str = "".join(char for char in price_str if char.isdigit() or char == ".")
        return float(clean_str) if clean_str else 0.0
