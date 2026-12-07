import allure
import pytest

from pages.leave_page import LeavePage

SCREENS = [
    ("TC_LV_01", "Leave List"),
    ("TC_LV_06", "My Leave List"),
    ("TC_LV_15", "Leave Types"),
    ("TC_LV_18", "Leave Entitlements"),
]


@allure.feature("Leave")
class TestLeave:

    @pytest.mark.regression
    @pytest.mark.parametrize("tc_id, title", SCREENS, ids=[s[0] for s in SCREENS])
    @allure.title("Leave screen opens: {title}")
    def test_leave_screen_opens(self, logged_in, tc_id, title):
        page = LeavePage(logged_in).open_screen(title)
        assert page.header() == "Leave"
        assert page.has_title(title)
