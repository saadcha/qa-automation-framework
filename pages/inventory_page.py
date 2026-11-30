from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort = page.locator("[data-test='product-sort-container']")
        self.prices = page.locator("[data-test='inventory-item-price']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")

    def expect_loaded(self):
        expect(self.page).to_have_url("https://www.saucedemo.com/inventory.html")

    def add_to_cart(self, product):
        self.page.click(f"[data-test='add-to-cart-{product}']")

    def sort_by(self, option):
        self.sort.select_option(option)

    def get_prices(self):
        return [float(p.replace("$", "")) for p in self.prices.all_text_contents()]

    def open_cart(self):
        self.cart_link.click()