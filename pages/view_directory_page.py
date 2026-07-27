from orange_hrm_playwright_framework import config
from orange_hrm_playwright_framework.constants import routes
from orange_hrm_playwright_framework.utils.logger import logger
from orange_hrm_playwright_framework.test_data import users_data
from playwright.sync_api import Page
class ViewDirectory:
    def __init__(self,page:Page):
        self.page = page
        self.employee_name_field = page.get_by_placeholder("Type for hints...")
        self.search_button = page.get_by_role("button",name=" Search ")
        self.employee_visible = page.get_by_text(users_data.DIRECTORY_SEARCH_EMPLOYEE)
        self.dropdown_option = page.get_by_role("option").filter(has_text=users_data.DIRECTORY_SEARCH_EMPLOYEE)

    def open(self):
        self.page.goto(config.BASE_URL+routes.VIEW_DIRECTORY_ROUTE)

    #method to enter username
    def enter_username(self,employeename):
        logger.info("Entering Employee Name")
        self.employee_name_field.fill(employeename)

    #methods to click on search button
    def click_search_button(self):
        logger.info("Clicking on Search Button")
        self.search_button.click()

    #business method to search employee in directory
    def search_employee(self,employeename):
        self.enter_username(employeename)
        logger.info("Waiting for dropwdown to appear")
        self.dropdown_option.wait_for(state="visible")
        logger.info("Clicking on dropdown")
        self.dropdown_option.click()
        self.click_search_button()