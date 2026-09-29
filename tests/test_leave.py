import time
import pytest
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLeave:

    # Helper method to login before each test
    def login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("Admin", "admin123")
        wait = WebDriverWait(driver, 10)
        wait.until(EC.url_contains("dashboard"))

    # Test 1: Navigate to Leave module
    def test_navigate_to_leave(self, driver):
        self.login(driver)

        wait = WebDriverWait(driver, 10)

        # Click on "Leave" in the left side menu
        leave_menu = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[text()='Leave']")
        ))
        leave_menu.click()

        time.sleep(2)

        # Verify we landed on the Leave page - check URL contains 'leave'
        assert "leave" in driver.current_url.lower(), f"Did not navigate to Leave page. Current URL: {driver.current_url}"
        print("✅ Navigate to Leave module test passed!")

    # Test 2: Verify Leave List page has loaded properly
    def test_leave_list_page_loads(self, driver):
        self.login(driver)

        wait = WebDriverWait(driver, 10)

        # Navigate to Leave
        leave_menu = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[text()='Leave']")
        ))
        leave_menu.click()

        time.sleep(2)

        # Check that the page has a header visible - any h5 or h6 heading on leave page
        heading = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h5 | //h6")
        ))
        assert heading.is_displayed(), "No heading visible on Leave page"
        print(f"✅ Leave page load test passed! Heading: {heading.text}")

    # Test 3: Search leave records by clicking Search without any filter
    def test_search_leave_records(self, driver):
        self.login(driver)

        wait = WebDriverWait(driver, 10)

        # Navigate to Leave
        leave_menu = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[text()='Leave']")
        ))
        leave_menu.click()

        time.sleep(2)

        # Click the Search button without applying any filter
        search_btn = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[normalize-space()='Search']")
        ))
        search_btn.click()

        time.sleep(3)

        # Check that the results table body is visible
        table = wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//div[@class='oxd-table-body']")
        ))
        assert table.is_displayed(), "Leave results table not visible after search"
        print("✅ Leave search test passed!")