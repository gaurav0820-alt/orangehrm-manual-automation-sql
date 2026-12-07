import allure
import pytest

from pages.pim_page import AddEmployeePage, EmployeeListPage
from utilities.data_factory import new_employee


@allure.feature("PIM - Employees")
class TestPIM:

    @pytest.mark.smoke
    @allure.title("TC_PIM_01/09/18, TC_SRCH_01, TC_EDT_05/08 Add, search and delete an employee")
    def test_add_search_delete_employee(self, logged_in):
        employee = new_employee()

        with allure.step("Add employee with a custom Employee Id"):
            add_page = AddEmployeePage(logged_in).load()
            add_page.add_employee(employee["first_name"], employee["last_name"], employee["employee_id"])
            assert add_page.is_saved()

        with allure.step("Find the employee by Id in the Employee List"):
            employees = EmployeeListPage(logged_in).load()
            employees.search_by_id(employee["employee_id"])
            assert employees.records_found() == 1
            row = employees.first_row()
            assert row["id"] == employee["employee_id"]
            assert employee["first_name"] in row["first_name"]
            assert row["last_name"] == employee["last_name"]

        with allure.step("Delete the employee and confirm it is gone"):
            employees.delete_first_row()
            assert "Successfully Deleted" in employees.toast_message()
            employees.load().search_by_id(employee["employee_id"])
            assert employees.records_found() == 0

    @pytest.mark.regression
    @allure.title("TC_PIM_04 Last Name is required")
    def test_last_name_required(self, logged_in):
        page = AddEmployeePage(logged_in).load()
        page.add_employee("Rahul", "")
        assert page.last_name_error() == "Required"

    @pytest.mark.regression
    @allure.title("TC_SRCH_02 Unknown Employee Id shows 'No Records Found'")
    def test_search_unknown_employee(self, logged_in):
        page = EmployeeListPage(logged_in).load()
        page.search_by_id("ZZ00000000")
        assert page.records_found() == 0

    @pytest.mark.regression
    @allure.title("TC_SRCH_09 Employee List shows all expected columns")
    def test_employee_list_columns(self, logged_in):
        page = EmployeeListPage(logged_in).load()
        headers = page.table_headers()
        for column in EmployeeListPage.EXPECTED_COLUMNS:
            assert any(h.startswith(column) for h in headers), f"Column '{column}' missing"
