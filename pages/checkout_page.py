from playwright.sync_api import Page, expect


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.error = page.locator("[data-test='error']")

    def start(self):
        self.page.click("[data-test='checkout']")

    def fill_info(self, first_name, last_name, postal_code):
        self.page.fill("[data-test='firstName']", first_name)
        self.page.fill("[data-test='lastName']", last_name)
        self.page.fill("[data-test='postalCode']", postal_code)

    def continue_(self):
        self.page.click("[data-test='continue']")

    def finish(self):
        self.page.click("[data-test='finish']")

    def expect_confirmation(self):
        expect(self.page.locator("[data-test='complete-header']")).to_have_text(
            "Thank you for your order!"
        )

    def expect_error(self, text):
        expect(self.error).to_contain_text(text)