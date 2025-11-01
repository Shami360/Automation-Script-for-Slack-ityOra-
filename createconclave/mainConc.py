from selenium import webdriver
from Login import LoginPage
from createConclave import createConclave
import time

# Step 1: Launch Browser
driver = webdriver.Chrome()
driver.get("https://web.conclavity.com")
driver.maximize_window()
time.sleep(3)

# Step 2: Perform Login using LoginPage class
login_page = LoginPage(driver)
login_page.login("user1@no-where-exist.com", "1234")

# Step 3: Verify Dashboard loaded
if "home" in driver.page_source.lower() or "profileinfo" in driver.current_url.lower():
    print("✅ Login successful and profileInfo loaded")
else:
    print("❌ Login failed or profileInfo not found")

# Step 4: Create Conclave
page = createConclave(driver)
page.click_add_and_select_conclave()
page.fill_conclave_form("QA_Test_Conclave", "ahtisham.shami.7834@gmail.com")

time.sleep(5)
driver.quit()
