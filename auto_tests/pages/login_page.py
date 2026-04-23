from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Selectors based on saucedemo.com
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"
        self.error_container = ".error-message-container.error, .error-message-container"

    def goto(self):
        self.page.goto("https://www.saucedemo.com/")
        self.page.wait_for_selector(self.username_input)

    def enter_username(self, username: str):
        self.page.fill(self.username_input, username)

    def enter_password(self, password: str):
        self.page.fill(self.password_input, password)

    def click_login(self):
        self.page.click(self.login_button)

    def login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_text(self) -> str:
        try:
            el = self.page.query_selector(self.error_container)
            return el.inner_text().strip() if el else ""
        except Exception:
            return ""

    def is_password_masked(self) -> bool:
        try:
            t = self.page.get_attribute(self.password_input, "type")
            return t == "password"
        except Exception:
            return False

