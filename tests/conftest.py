import pytest
from playwright.sync_api import Page
from orange_hrm_playwright_framework.pages.add_employee_page import AddEmployee
from orange_hrm_playwright_framework.pages.login_page import LoginPage
from orange_hrm_playwright_framework.pages.dashboard_page import DashboardPage
from orange_hrm_playwright_framework.pages.pim_page import PimPage
from orange_hrm_playwright_framework.pages.view_personal_details_page import ViewPersonalDetails
from orange_hrm_playwright_framework.pages.view_employee_list_page import ViewEmployeeList
from orange_hrm_playwright_framework.pages.view_directory_page import ViewDirectory
from orange_hrm_playwright_framework.utils.logger import logger
from orange_hrm_playwright_framework.utils.screenshots import take_screenshot

#creating a fixture to get the obj of LoginPage class which we will pass to test functions. By doing this we
#cont-avoided writing this step in each test case

@pytest.fixture
def login_page(page:Page):
    login_page_obj = LoginPage(page)
    return login_page_obj

@pytest.fixture
def dashboard_page(page: Page):
    dashboard_page_obj = DashboardPage(page)
    return dashboard_page_obj

#directly returned obj without creating separate variable, as eventually pim_page will catch that obj
@pytest.fixture
def pim_page(page:Page):
     return PimPage(page)

@pytest.fixture
def add_emp_page(page: Page):
    return AddEmployee(page)

@pytest.fixture
def view_personal_details_page(page:Page):
    return ViewPersonalDetails(page)

@pytest.fixture
def view_employee_list(page:Page):
    return ViewEmployeeList(page)

@pytest.fixture
def view_directory_page(page: Page):
    return ViewDirectory(page)

#Implementing screenshot taking functionality on test failure using hooks

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        if report.passed:
            logger.info("TEST:PASSED")
        logger.info("="*60)

    if report.when == "call" and report.failed:
        logger.info("TEST: FAIL")
        page = item.funcargs.get("page")
        if page:
            #Moved screenshot directory creation, screenshot taking into utils/screeenshot.py module
            screenshot_path = take_screenshot(page,item.name)
            logger.info(f"Screenshot saved at: {screenshot_path}")

#for implementation of loggers
@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    logger.info("="*60)
    logger.info(f"Start Test: {item.name}")
    logger.info("="*60)

