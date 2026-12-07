import allure
import pytest

from pages.admin_page import SystemUsersPage


@allure.feature("Admin - User Management")
class TestAdminUsers:

    @pytest.mark.smoke
    @allure.title("TC_ADM_01 Search by username 'Admin' returns the Admin user")
    def test_search_existing_user(self, logged_in):
        page = SystemUsersPage(logged_in).load()
        page.search_by_username("Admin")
        assert page.records_found() >= 1
        assert "Admin" in page.usernames()

    @pytest.mark.regression
    @allure.title("TC_ADM_02 Search by unknown username shows 'No Records Found'")
    def test_search_unknown_user(self, logged_in):
        page = SystemUsersPage(logged_in).load()
        page.search_by_username("no_such_user_9x7")
        assert page.records_found() == 0

    @pytest.mark.regression
    @allure.title("TC_ADM_03 Filter by role 'Admin' shows only Admin users")
    def test_filter_by_role(self, logged_in):
        page = SystemUsersPage(logged_in).load()
        page.filter_by_role("Admin")
        roles = page.roles()
        assert roles, "Expected at least one Admin user"
        assert set(roles) == {"Admin"}
