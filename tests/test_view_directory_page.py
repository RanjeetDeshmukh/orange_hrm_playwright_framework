from orange_hrm_playwright_framework.test_data import users_data
from playwright.sync_api import expect

def test_search_employee(login_page,dashboard_page,view_directory_page):
    login_page.open()
    login_page.login(users_data.ADMIN["username"],users_data.ADMIN["password"])
    dashboard_page.click_directory()
    #search the employee name in directory
    view_directory_page.search_employee(users_data.DIRECTORY_SEARCH_EMPLOYEE[0:4])

    #assert that the user is present
    expect(view_directory_page.employee_visible).to_be_visible()

