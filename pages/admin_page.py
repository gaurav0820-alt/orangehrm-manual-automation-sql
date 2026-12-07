from pages.base_page import BasePage


class SystemUsersPage(BasePage):
    """Admin > User Management > Users"""

    ROLE_COLUMN = 2       # cells: checkbox, Username, User Role, Employee Name, Status, Actions
    USERNAME_COLUMN = 1

    def load(self):
        return self.open("admin/viewSystemUsers")

    def search_by_username(self, username: str):
        self.type_in_field("Username", username)
        self.click(self.SUBMIT)

    def filter_by_role(self, role: str):
        self.choose_option("User Role", role)
        self.click(self.SUBMIT)

    def roles(self) -> list[str]:
        return self.column_values(self.ROLE_COLUMN)

    def usernames(self) -> list[str]:
        return self.column_values(self.USERNAME_COLUMN)
