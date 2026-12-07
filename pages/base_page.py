"""BasePage with helpers tuned for OrangeHRM's Vue-based UI."""
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utilities.config_reader import ConfigReader
from utilities.logger import get_logger


class BasePage:
    LOADER = (By.CSS_SELECTOR, ".oxd-loading-spinner, .oxd-form-loader")
    TOAST = (By.CSS_SELECTOR, ".oxd-toast")
    HEADER = (By.CSS_SELECTOR, ".oxd-topbar-header-breadcrumb h6")
    PAGE_TITLE = "//*[self::h5 or self::h6][normalize-space()='{}']"
    INPUT_BY_LABEL = ("//label[normalize-space()='{}']/ancestor::div[contains(@class,'oxd-input-group')]"
                      "//input")
    ERROR_BY_LABEL = ("//label[normalize-space()='{}']/ancestor::div[contains(@class,'oxd-input-group')]"
                      "//span[contains(@class,'oxd-input-field-error-message')]")
    SELECT_BY_LABEL = ("//label[normalize-space()='{}']/ancestor::div[contains(@class,'oxd-input-group')]"
                       "//div[contains(@class,'oxd-select-text')]")
    DROPDOWN_OPTION = "//div[@role='listbox']//span[normalize-space()='{}']"
    RECORDS_FOUND = (By.XPATH, "//span[contains(normalize-space(),'Found')]")
    TABLE_ROWS = (By.CSS_SELECTOR, ".oxd-table-body .oxd-table-card")
    TABLE_HEADERS = (By.CSS_SELECTOR, ".oxd-table-header .oxd-table-header-cell")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.timeout = ConfigReader.explicit_wait()
        self.wait = WebDriverWait(driver, self.timeout)
        self.log = get_logger(self.__class__.__name__)

    def open(self, path: str):
        url = f"{ConfigReader.base_url()}/web/index.php/{path.lstrip('/')}"
        self.log.info("Open %s", url)
        self.driver.get(url)
        self.wait_for_loading()
        return self

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    def wait_for_loading(self):
        try:
            WebDriverWait(self.driver, self.timeout).until(
                EC.invisibility_of_element_located(self.LOADER))
        except TimeoutException:
            self.log.warning("Loader still visible after %ss", self.timeout)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)
        self.wait_for_loading()

    def type(self, locator, text):
        element = self.find(locator)
        # Vue inputs ignore element.clear(), so select-all + delete instead
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.DELETE)
        element.send_keys(str(text))

    def type_in_field(self, label: str, text):
        self.type((By.XPATH, self.INPUT_BY_LABEL.format(label)), text)

    def field_error(self, label: str) -> str:
        return self.find((By.XPATH, self.ERROR_BY_LABEL.format(label))).text.strip()

    def choose_option(self, label: str, option: str):
        self.click((By.XPATH, self.SELECT_BY_LABEL.format(label)))
        self.click((By.XPATH, self.DROPDOWN_OPTION.format(option)))

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def is_visible(self, locator, timeout: int | None = None) -> bool:
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def header(self) -> str:
        return self.get_text(self.HEADER)

    def has_title(self, title: str) -> bool:
        return self.is_visible((By.XPATH, self.PAGE_TITLE.format(title)))

    def toast_message(self) -> str:
        return self.get_text(self.TOAST)

    # ---------- tables ----------
    def records_found(self) -> int:
        """'(12) Records Found' -> 12, 'No Records Found' -> 0"""
        self.wait_for_loading()
        text = self.get_text(self.RECORDS_FOUND)
        digits = "".join(ch for ch in text if ch.isdigit())
        return int(digits) if digits else 0

    def table_rows(self) -> list:
        self.wait_for_loading()
        return self.driver.find_elements(*self.TABLE_ROWS)

    def column_values(self, index: int) -> list[str]:
        """Text of one column (0 = first cell, usually the checkbox) for every row."""
        return [row.find_elements(By.CSS_SELECTOR, ".oxd-table-cell")[index].text.strip()
                for row in self.table_rows()]

    def table_headers(self) -> list[str]:
        return [h.text.replace("\n", " ").strip() for h in self.driver.find_elements(*self.TABLE_HEADERS)]
