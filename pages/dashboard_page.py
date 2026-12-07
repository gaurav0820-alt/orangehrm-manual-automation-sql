from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
    WIDGET = "//div[contains(@class,'orangehrm-dashboard-widget')]//p[normalize-space()='{}']"
    MENU_ITEM = "//ul[contains(@class,'oxd-main-menu')]//span[normalize-space()='{}']"
    USER_DROPDOWN = (By.CSS_SELECTOR, ".oxd-userdropdown-tab")
    LOGOUT = (By.XPATH, "//a[normalize-space()='Logout']")

    def load(self):
        return self.open("dashboard/index")

    def is_loaded(self) -> bool:
        return "dashboard" in self.current_url and self.header() == "Dashboard"

    def is_widget_visible(self, name: str) -> bool:
        return self.is_visible((By.XPATH, self.WIDGET.format(name)))

    def open_menu(self, name: str):
        self.click((By.XPATH, self.MENU_ITEM.format(name)))

    def logout(self):
        self.click(self.USER_DROPDOWN)
        self.click(self.LOGOUT)
