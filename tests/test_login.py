import allure
import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utilities.config_reader import ConfigReader
from utilities.data_readers import read_excel

INVALID_LOGINS = read_excel("login_data.xlsx", "invalid_login")


@allure.feature("Login")
class TestLogin:

    @pytest.mark.smoke
    @allure.title("TC_LGN_01 Valid admin login opens the Dashboard")
    def test_valid_login(self, driver):
        LoginPage(driver).load().login(*ConfigReader.admin_credentials())
        assert DashboardPage(driver).is_loaded()

    @pytest.mark.regression
    @pytest.mark.parametrize("row", INVALID_LOGINS, ids=[r["tc_id"] for r in INVALID_LOGINS])
    @allure.title("Invalid login shows 'Invalid credentials' (data-driven from Excel)")
    def test_invalid_login(self, driver, row):
        page = LoginPage(driver).load()
        page.login(row["username"], row["password"])
        assert page.error_message() == row["expected_message"]
        assert page.is_loaded()

    @pytest.mark.regression
    @pytest.mark.parametrize("username, password, empty_fields", [
        ("", "admin123", ["Username"]),
        ("Admin", "", ["Password"]),
        ("", "", ["Username", "Password"]),
    ], ids=["TC_LGN_05", "TC_LGN_06", "TC_LGN_07"])
    @allure.title("Empty fields show 'Required'")
    def test_required_fields(self, driver, username, password, empty_fields):
        page = LoginPage(driver).load()
        page.login(username, password)
        for field in empty_fields:
            assert page.required_message(field) == "Required"

    @pytest.mark.smoke
    @allure.title("TC_LGN_12 Logout returns to the login page")
    def test_logout(self, logged_in):
        DashboardPage(logged_in).logout()
        assert LoginPage(logged_in).is_loaded()

    @pytest.mark.regression
    @allure.title("TC_LGN_15 'Forgot your password?' opens Reset Password")
    def test_forgot_password_link(self, driver):
        page = LoginPage(driver).load()
        page.open_forgot_password()
        assert "requestPasswordResetCode" in page.current_url
        assert page.has_title("Reset Password")
