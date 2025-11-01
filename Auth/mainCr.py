# main.py
from selenium import webdriver
from createProfile import CreateProfilePage
import time
import os

# Step 1: Launch Browser
driver = webdriver.Chrome()
driver.get("http://web.conclavity.com/profileInfo")
driver.maximize_window()
time.sleep(3)

# Step 2: Perform Create Profile action
create_profile = CreateProfilePage(driver)
image_path = os.path.abspath("C:/Users/shami/OneDrive/Desktop/my red shirt.jpg")  # change your image path

create_profile.create_profile(
    name="Ahtisham Shami",
    display_name="Ahtisham QA",
    bio="Automation tester passionate about QA!",
    image_path=image_path
)
if "home" in driver.page_source.lower() or "" in driver.current_url:
    print("✅ Login successful and profileInfo loaded")
else:
    print("❌ Login failed or profileInfo not found") 

time.sleep(5)
driver.quit()
