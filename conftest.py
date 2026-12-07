"""Fixtures: browser, logged-in session, database connection, screenshots on failure."""
import re
from datetime import datetime
from pathlib import Path

import allure
import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from utilities.config_reader import ConfigReader

SCREENSHOT_DIR = Path(__file__).parent / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption("--browser", default=ConfigReader.browser(), choices=["chrome", "firefox", "edge"])
    parser.addoption("--headless", action="store_true", default=ConfigReader.headless())


def _create_driver(browser: str, headless: bool):
    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    elif browser == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Edge(options=options)
    else:
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        for arg in ("--window-size=1920,1080", "--no-sandbox", "--disable-dev-shm-usage"):
            options.add_argument(arg)
        driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(ConfigReader.page_load_timeout())
    if not headless:
        driver.maximize_window()
    return driver


@pytest.fixture
def driver(request):
    drv = _create_driver(request.config.getoption("--browser"), request.config.getoption("--headless"))
    yield drv
    drv.quit()


@pytest.fixture
def logged_in(driver):
    """Browser already logged in as the admin user."""
    username, password = ConfigReader.admin_credentials()
    LoginPage(driver).load().login(username, password)
    return driver


@pytest.fixture(scope="session")
def db():
    if not ConfigReader.db_enabled():
        pytest.skip("Database checks are off. Run OrangeHRM locally and set [database] enabled = true")
    from db.db_client import DBClient
    client = DBClient()
    yield client
    client.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver") or item.funcargs.get("logged_in")
        if drv is not None:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            safe_name = re.sub(r"[^\w.-]", "_", item.name)
            path = SCREENSHOT_DIR / f"{safe_name}_{datetime.now():%H%M%S}.png"
            drv.save_screenshot(str(path))
            allure.attach.file(str(path), name=item.name, attachment_type=allure.attachment_type.PNG)
