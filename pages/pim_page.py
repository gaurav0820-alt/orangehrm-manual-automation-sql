from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class AddEmployeePage(BasePage):
    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME = (By.NAME, "lastName")
    LAST_NAME_ERROR = (By.XPATH, "//input[@name='lastName']/following::span"
                                 "[contains(@class,'oxd-input-field-error-message')][1]")

    def load(self):
        return self.open("pim/addEmployee")

    def add_employee(self, first_name: str, last_name: str, employee_id: str | None = None):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        if employee_id:
            self.type_in_field("Employee Id", employee_id)
        self.click(self.SUBMIT)

    def last_name_error(self) -> str:
        return self.get_text(self.LAST_NAME_ERROR)

    def is_saved(self) -> bool:
        """After a successful save OrangeHRM opens the employee's Personal Details page."""
        return self.wait.until(EC.url_contains("viewPersonalDetails")) is True


class EmployeeListPage(BasePage):
    TRASH_IN_ROW = (By.XPATH, "//div[contains(@class,'oxd-table-card')]//i[contains(@class,'bi-trash')]/parent::button")
    CONFIRM_DELETE = (By.XPATH, "//button[normalize-space()='Yes, Delete']")
    EXPECTED_COLUMNS = ["Id", "First (& Middle) Name", "Last Name", "Job Title",
                        "Employment Status", "Sub Unit", "Supervisor", "Actions"]

    def load(self):
        return self.open("pim/viewEmployeeList")

    def search_by_id(self, employee_id: str):
        self.type_in_field("Employee Id", employee_id)
        self.click(self.SUBMIT)
        self.wait_for_loading()

    def first_row(self) -> dict:
        cells = [c.text.strip() for c in self.table_rows()[0].find_elements(By.CSS_SELECTOR, ".oxd-table-cell")]
        return {"id": cells[1], "first_name": cells[2], "last_name": cells[3]}

    def delete_first_row(self):
        self.click(self.TRASH_IN_ROW)
        self.click(self.CONFIRM_DELETE)
