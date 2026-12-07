from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_ALERT = (By.CSS_SELECTOR, ".oxd-alert-content-text")
    FORGOT_PASSWORD = (By.CSS_SELECTOR, "p.orangehrm-login-forgot-header")
    LOGIN_TITLE = (By.CSS_SELECTOR, "h5.orangehrm-login-title")

    def load(self):
        return self.open("auth/login")

    def is_loaded(self) -> bool:
        return self.is_visible(self.LOGIN_TITLE) and "auth/login" in self.current_url

    def login(self, username: str, password: str):
        self.type(self.USERNAME, username or "")
        self.type(self.PASSWORD, password or "")
        self.click(self.LOGIN_BUTTON)

    def error_message(self) -> str:
        return self.get_text(self.ERROR_ALERT)

    def required_message(self, field: str) -> str:
        """field = 'Username' or 'Password'"""
        return self.field_error(field)

    def open_forgot_password(self):
        self.click(self.FORGOT_PASSWORD)
