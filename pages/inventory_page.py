from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.title_span = page.locator(".title")
        self.shopping_cart_badge = page.locator(".shopping_cart_badge")
        self.add_backpack_button = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")

    def validate_on_inventory_page(self):
        expect(self.title_span).to_be_visible()
        expect(self.title_span).to_have_text("Products")

    def add_backpack_to_cart(self):
        self.add_backpack_button.click()

    def validate_cart_badge_count(self, expected_count: str):
        expect(self.shopping_cart_badge).to_have_text(expected_count)