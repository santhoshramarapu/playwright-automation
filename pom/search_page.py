from pom.base_page import BasePage


class SearchPage(BasePage):
    SEARCH_INPUT = "input[placeholder*='Search']"
    SEARCH_SUBMIT_ICON = ".search-icon-class"
    PRODUCT_CARDS = "[data-testid='product-card']"
    ADD_TO_CART_BUTTON = "button:has-text('ADD')"
    INCREMENT_QUANTITY_BUTTON = "div[class*='QuantityButton'] button:has-text('+')"
    CART_BADGE_COUNT = "[class*='CartCountBadge']"

    def search_product(self, item_name: str):
        """Search for a product and wait for the first results to appear."""
        self.fill(self.SEARCH_INPUT, item_name)
        self.page.keyboard.press("Enter")
        self.page.wait_for_selector(self.PRODUCT_CARDS, state="visible", timeout=5000)

    def search_and_add_first_item(self, item_name: str):
        """Search for an item and add the first result to the cart."""
        self.search_product(item_name)
        self.add_first_result_to_cart()

    def add_first_result_to_cart(self):
        """Add the first search result to the cart."""
        first_product_btn = f"{self.PRODUCT_CARDS} >> nth=0 >> {self.ADD_TO_CART_BUTTON}"
        self.click(first_product_btn)

    def increase_item_quantity(self):
        """Increase the quantity of the first visible product."""
        first_product_add_more = (
            f"{self.PRODUCT_CARDS} >> nth=0 >> {self.INCREMENT_QUANTITY_BUTTON}"
        )
        self.click(first_product_add_more)

    def get_cart_badge_count(self) -> int:
        """Return the cart count shown in the header badge."""
        count_text = self.get_element_text(self.CART_BADGE_COUNT)
        return int(count_text.strip()) if count_text else 0
