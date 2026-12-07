"""Backend validation: compare what the UI shows with what is stored in MySQL/MariaDB.

Runs only against a local OrangeHRM (see docker-compose.yml and README).
"""
import allure
import pytest

from db import queries
from pages.admin_page import SystemUsersPage
from pages.leave_page import LeavePage
from pages.pim_page import AddEmployeePage, EmployeeListPage
from utilities.data_factory import new_employee

pytestmark = [pytest.mark.db, allure.feature("Database Validation")]


@allure.title("TC_DB_01 Employee added in the UI is stored correctly in hs_hr_employee")
def test_new_employee_saved_in_database(logged_in, db):
    employee = new_employee()
    add_page = AddEmployeePage(logged_in).load()
    add_page.add_employee(employee["first_name"], employee["last_name"], employee["employee_id"])
    assert add_page.is_saved()

    row = db.fetch_one(queries.EMPLOYEE_BY_EMPLOYEE_ID, (employee["employee_id"],))
    assert row is not None, "Employee not found in the database"
    assert row["emp_firstname"] == employee["first_name"]
    assert row["emp_lastname"] == employee["last_name"]

    employees = EmployeeListPage(logged_in).load()  # clean up
    employees.search_by_id(employee["employee_id"])
    employees.delete_first_row()


@allure.title("TC_DB_02 Role shown for 'Admin' in the UI matches ohrm_user + ohrm_user_role (JOIN)")
def test_admin_role_matches_database(logged_in, db):
    page = SystemUsersPage(logged_in).load()
    page.search_by_username("Admin")
    ui_role = page.roles()[0]

    row = db.fetch_one(queries.USER_ROLE_BY_USERNAME, ("Admin",))
    assert row is not None
    assert ui_role == row["role_name"]


@allure.title("TC_DB_03 Employee List 'Records Found' equals current employees in the database")
def test_employee_count_matches_database(logged_in, db):
    ui_count = EmployeeListPage(logged_in).load().records_found()
    db_count = db.fetch_one(queries.CURRENT_EMPLOYEE_COUNT)["total"]
    assert ui_count == db_count


@allure.title("TC_DB_04 Leave types in the UI match ohrm_leave_type")
def test_leave_types_match_database(logged_in, db):
    ui_types = sorted(LeavePage(logged_in).leave_type_names())
    db_types = sorted(r["name"] for r in db.fetch_all(queries.ACTIVE_LEAVE_TYPES))
    assert ui_types == db_types


@allure.title("TC_DB_05 No duplicate Employee Ids (GROUP BY / HAVING)")
def test_no_duplicate_employee_ids(db):
    assert db.fetch_all(queries.DUPLICATE_EMPLOYEE_IDS) == []


@allure.title("TC_DB_06 Every login user is linked to an existing employee (LEFT JOIN)")
def test_no_users_without_employee(db):
    assert db.fetch_all(queries.USERS_WITHOUT_EMPLOYEE) == []


@allure.title("TC_DB_07 No leave request points to an unknown employee (subquery)")
def test_no_orphan_leave_requests(db):
    assert db.fetch_one(queries.LEAVE_REQUESTS_WITH_UNKNOWN_EMPLOYEE)["orphan_requests"] == 0
