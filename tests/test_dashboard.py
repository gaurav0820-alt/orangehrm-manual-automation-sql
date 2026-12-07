import allure
import pytest

from pages.dashboard_page import DashboardPage

WIDGETS = [
    ("TC_DSH_01", "Time at Work"),
    ("TC_DSH_02", "My Actions"),
    ("TC_DSH_03", "Quick Launch"),
    ("TC_DSH_04", "Buzz Latest Posts"),
    ("TC_DSH_05", "Employees on Leave Today"),
    ("TC_DSH_06", "Employee Distribution by Sub Unit"),
    ("TC_DSH_07", "Employee Distribution by Location"),
]


@allure.feature("Dashboard")
class TestDashboard:

    @pytest.mark.smoke
    @allure.title("TC_DSH_12 Page header shows 'Dashboard' after login")
    def test_dashboard_header(self, logged_in):
        assert DashboardPage(logged_in).header() == "Dashboard"

    @pytest.mark.regression
    @pytest.mark.parametrize("tc_id, widget", WIDGETS, ids=[w[0] for w in WIDGETS])
    @allure.title("Dashboard widget is displayed: {widget}")
    def test_widget_displayed(self, logged_in, tc_id, widget):
        assert DashboardPage(logged_in).is_widget_visible(widget)
