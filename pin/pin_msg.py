from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time


class SendAndPinAction:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_conclave(self, conclave_name):
        """Open existing Conclave by name"""
        conclave_xpath = f"//p[contains(text(),'{conclave_name}')]"
        conclave = self.wait.until(EC.element_to_be_clickable((By.XPATH, conclave_xpath)))
        conclave.click()
        print(f"📂 Opened existing Conclave: {conclave_name}")
        time.sleep(3)

    def pin_static_message(self, message_id, message_text=None):
        """Pin a message by static message ID"""
        try:
            wait = WebDriverWait(self.driver, 15)
            actions = ActionChains(self.driver)

            # 1️⃣ Locate the static message div by ID
            msg_xpath = f"//div[@data-message-id='{message_id}']"
            msg_div = wait.until(EC.presence_of_element_located((By.XPATH, msg_xpath)))

            # Optional: verify text if provided
            if message_text:
                if message_text not in msg_div.text:
                    print("⚠️ Text not matched! But proceeding with hover...")

            # 2️⃣ Hover to reveal dropdown
            actions.move_to_element(msg_div).perform()
            time.sleep(1)
            print("🖱️ Hovered on static message.")

            # 3️⃣ Click dropdown button that appears
            dropdown_button = wait.until(EC.element_to_be_clickable((
                By.XPATH, f"{msg_xpath}//button[contains(@class,'rounded-full')]"
            )))
            dropdown_button.click()
            print("📥 Dropdown icon clicked.")

            # 4️⃣ Click “Pin” option
            pin_button = wait.until(EC.element_to_be_clickable((
                By.XPATH, "//li[.//img[@alt='Pin']] | //li[normalize-space()='Unpin']"
            )))
            pin_button.click()
            print("📌 Pin option clicked.")
            time.sleep(3)

            # 5️⃣ Click “Save” (if visible)
            try:
                save_button = wait.until(EC.element_to_be_clickable((
                    By.XPATH, "//li[.//img[@alt='Save']]"
                )))
                time.sleep(1.5)  # wait for dropdown animation
                save_button.click()
                print("💾 Save button clicked.")
            except Exception:
                print("⚠️ Save button not found.")

        except Exception as e:
            print(f"❌ Error while pinning message: {e}")
            time.sleep(2)