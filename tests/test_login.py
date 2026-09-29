import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:

    # Test 1: Valid login - should land on dashboard
    def test_valid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("Admin", "admin123")

        dashboard = DashboardPage(driver)

        # Check that we actually landed on the dashboard
        assert dashboard.is_loaded(), "Dashboard did not load after valid login"
        print("✅ Valid login test passed!")

    # Test 2: Invalid login - should show error message
    def test_invalid_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("wronguser", "wrongpassword")

        error_msg = login_page.get_error_message()

        # Check that the error message contains expected text
        assert "Invalid credentials" in error_msg, f"Unexpected error message: {error_msg}"
        print("✅ Invalid login test passed!")

    # Test 3: Blank credentials - should show Required validation message
    def test_blank_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_login()  # clicking login without entering anything

        wait = WebDriverWait(driver, 10)

        # OrangeHRM renders 'Required' dynamically via JS so we use explicit wait
        # instead of checking page_source which doesn't work for dynamic content
        required_msg = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//span[text()='Required']")
        ))
        assert required_msg.is_displayed(), "Required validation message not shown"
        print("✅ Blank login test passed!")

    # Test 4: Logout after valid login
    def test_logout(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("Admin", "admin123")

        dashboard = DashboardPage(driver)
        assert dashboard.is_loaded(), "Login failed, can't test logout"

        dashboard.logout()

        # After logout, we should be back on login page
        assert "login" in driver.current_url, "Did not redirect to login page after logout"
        print("✅ Logout test passed!")