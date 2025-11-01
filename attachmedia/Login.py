from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.email_input = (By.XPATH, "//input[@type='email']")
        self.continue_btn = (By.XPATH, "//button[contains(text(),'Next')]")
        self.otp_inputs = (By.CSS_SELECTOR, "input[type='tel']")

    def login(self, email, otp):
        wait = WebDriverWait(self.driver, 15)
        overall_status = True  # Track full login success/failure

        # Step 1: Enter Email
        try:
            email_field = wait.until(EC.visibility_of_element_located(self.email_input))
            email_field.send_keys(email)
            print("✅ Step 1 Passed: Email entered successfully.")
            time.sleep(1)
        except Exception as e:
            print("❌ Step 1 Failed: Unable to enter email →", e)
            overall_status = False

        # Step 2: Click Continue
        try:
            continue_btn = wait.until(EC.element_to_be_clickable(self.continue_btn))
            continue_btn.click()
            print("✅ Step 2 Passed: Continue button clicked.")
            time.sleep(2)
        except Exception as e:
            print("❌ Step 2 Failed: Continue button not clickable →", e)
            overall_status = False

        # Step 3: Enter Static OTP
        try:
            otp_boxes = wait.until(EC.presence_of_all_elements_located(self.otp_inputs))
            if len(otp_boxes) == len(otp):
                for i in range(len(otp)):
                    otp_boxes[i].send_keys(otp[i])
                print("✅ Step 3 Passed: Static OTP entered successfully.")
            else:
                print("⚠️ Step 3 Warning: OTP box count mismatch.")
                overall_status = False
            time.sleep(3)
        except Exception as e:
            print("❌ Step 3 Failed: Unable to enter OTP →", e)
            overall_status = False

        # ✅ Final Result
        if overall_status:
            print("\n🎉 Login process completed successfully!\n")
        else:
            print("\n❌ Login process failed — check above steps for details.\n")
