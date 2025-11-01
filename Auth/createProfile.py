# CreateProfile.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class CreateProfilePage:
    def __init__(self, driver):
        self.driver = driver
        self.name_field = (By.XPATH, "//input[@placeholder='Enter your name']")
        self.display_name_field = (By.XPATH, "//input[@placeholder='Enter display name']")
        self.bio_field = (By.XPATH, "//textarea[@placeholder='Write something about yourself...']")
        self.upload_input = (By.XPATH, "//input[@type='file']")
        self.next_button = (By.XPATH, "//button[contains(text(),'Next')]")

    def create_profile(self, name, display_name, bio, image_path):
        wait = WebDriverWait(self.driver, 15)
        overall_status = True

        # Step 1: Enter Name
        try:
            wait.until(EC.visibility_of_element_located(self.name_field)).send_keys(name)
            print("✅ Step 1 Passed: Name entered.")
        except Exception as e:
            print("❌ Step 1 Failed: Unable to enter name →", e)
            overall_status = False

        # Step 2: Enter Display Name
        try:
            wait.until(EC.visibility_of_element_located(self.display_name_field)).send_keys(display_name)
            print("✅ Step 2 Passed: Display name entered.")
        except Exception as e:
            print("❌ Step 2 Failed: Unable to enter display name →", e)
            overall_status = False

        # Step 3: Enter Bio
        try:
            wait.until(EC.visibility_of_element_located(self.bio_field)).send_keys(bio)
            print("✅ Step 3 Passed: Bio entered.")
        except Exception as e:
            print("⚠️ Step 3 Skipped: Bio field not found or optional →", e)

        # Step 4: Upload Profile Image
        try:
            upload_input = wait.until(EC.presence_of_element_located(self.upload_input))
            upload_input.send_keys(image_path)
            print("✅ Step 4 Passed: Profile picture uploaded.")
            time.sleep(3)
        except Exception as e:
            print("❌ Step 4 Failed: Unable to upload image →", e)
            overall_status = False

        # Step 5: Click Next
        try:
            next_btn = wait.until(EC.element_to_be_clickable(self.next_button))
            next_btn.click()
            print("✅ Step 5 Passed: Next button clicked.")
            time.sleep(3)
        except Exception as e:
            print("❌ Step 5 Failed: Next button not clickable →", e)
            overall_status = False

        # ✅ Final Result
        if overall_status:
            print("\n🎉 Profile created successfully!\n")
        else:
            print("\n❌ Profile creation failed — check above steps for details.\n")

def click_settings_button(self):
    wait = WebDriverWait(self.driver, 15)
    settings_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'rounded-full')]")))
    settings_btn.click()
    print("✅ Settings button clicked successfully!")