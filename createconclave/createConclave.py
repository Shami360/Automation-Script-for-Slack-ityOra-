from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

class createConclave:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Locators
        self.add_button = (By.XPATH, "//button[contains(@class,'bg-orange-500')]")
        self.conclaves_option = (By.XPATH, "//button[contains(@class,'w-full flex items-start') and .//p[text()='Conclaves']]")
        self.conclave_name_field = (By.XPATH, "//input[@type='text' and @maxlength='20']")
        self.add_member_field = (By.XPATH, "//input[@placeholder='Type a name...']")
        self.next_button = (By.XPATH, "//button[contains(text(),'Next')]")

    def click_add_and_select_conclave(self):
        try:
            plus_btn = self.wait.until(EC.element_to_be_clickable(self.add_button))
            plus_btn.click()
            print("➕ Clicked on + button")
            time.sleep(2)

            conclaves_btn = self.wait.until(EC.element_to_be_clickable(self.conclaves_option))
            conclaves_btn.click()
            print("🌀 Clicked on Conclaves option")
            time.sleep(3)

        except Exception as e:
            print("❌ Error during Conclave creation navigation:", e)

    def fill_conclave_form(self, conclave_name, member_email):
        try:
            # Fill Conclave Name
            name_input = self.wait.until(EC.presence_of_element_located(self.conclave_name_field))
            name_input.send_keys(conclave_name)
            print(f"📝 Conclave Name entered: {conclave_name}")

            # Type email in Add Member input
            member_input = self.wait.until(EC.presence_of_element_located(self.add_member_field))
            member_input.clear()
            member_input.send_keys(member_email)
            print(f"⌨️ Typed member email: {member_email}")

            # Wait for the suggestion dropdown to appear and click the matching email
            suggestion = self.wait.until(EC.visibility_of_element_located(
                (By.XPATH, f"//span[contains(text(),'{member_email}')]")
            ))
            self.driver.execute_script("arguments[0].click();", suggestion)
            print(f"✅ Member selected from dropdown: {member_email}")
            time.sleep(2)

            # Click Next
            next_btn = self.wait.until(EC.element_to_be_clickable(self.next_button))
            self.driver.execute_script("arguments[0].click();", next_btn)
            print("➡️ Clicked Next button")
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error while filling Conclave form: {e}")
