# main.py
from selenium import webdriver
from Login import LoginPage
from createProfile import CreateProfilePage
import time
import os

# Step 1: Launch Browser
driver = webdriver.Chrome()
driver.get("http://web.conclavity.com")
driver.maximize_window()
time.sleep(3)

# Step 2: Perform Login using LoginPage class
login_page = LoginPage(driver)
login_page.login("user1@no-where-exist.com", "1234")

# Step 3: Verify Dashboard loaded
if "home" in driver.page_source.lower() or "profileInfo" in driver.current_url:
    print("✅ Login successful and profileInfo loaded")
else:
    print("❌ Login failed or profileInfo not found")  
     

time.sleep(5)
driver.quit()

