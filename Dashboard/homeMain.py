from selenium import webdriver
from Login import LoginPage
from homeNavigation import NavigationPage
import time

driver = webdriver.Chrome()
driver.get("http://web.conclavity.com")
driver.maximize_window()
time.sleep(3)

# Step 1: Login (use static test credentials)
login_page = LoginPage(driver)
login_page.login("user1@no-where-exist.com", "1234")
time.sleep(3)

# Step 2: Navigation tests
nav_page = NavigationPage(driver)
nav_page.test_navigation_and_settings()

time.sleep(3)

