from pages.base_page import BasePage


class LeavePage(BasePage):
    """Leave module screens used by the tests."""

    SCREENS = {
        "Leave List": "leave/viewLeaveList",
        "My Leave List": "leave/viewMyLeaveList",
        "Leave Types": "leave/leaveTypeList",
        "Leave Entitlements": "leave/viewLeaveEntitlements",
    }
    NAME_COLUMN = 1  # Leave Types table: checkbox, Name, Actions

    def open_screen(self, title: str):
        return self.open(self.SCREENS[title])

    def leave_type_names(self) -> list[str]:
        self.open_screen("Leave Types")
        return self.column_values(self.NAME_COLUMN)
