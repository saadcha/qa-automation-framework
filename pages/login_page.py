from playwright.sync_api import Page, expect


class LoginPage:
    URL = "https://www.saucedemo.com"

    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator("[data-test='username']")
        self.password = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error = page.locator("[data-test='error']")

    def open(self):
        self.page.goto(self.URL)

    def login(self, user, password="secret_sauce"):
        self.username.fill(user)
        self.password.fill(password)
        self.login_button.click()

    def expect_error(self, text):
        expect(self.error).to_contain_text(text)