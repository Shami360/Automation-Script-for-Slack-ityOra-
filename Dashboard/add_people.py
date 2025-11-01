from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class OpenConclaveAction:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        # ✅ Locators
        self.conclave_card = (By.XPATH, "//div[contains(@class,'ConclaveCard') or contains(.,'Conclave')]")
        self.add_people_btn = (By.XPATH, "//button[contains(.,'Add people')]")
        self.member_input = (By.XPATH, "//div[@class='relative']//input[@placeholder='Search by email']")
        self.add_member_btn = (
            By.XPATH,
            "//button[contains(@class,'bg-primary') and contains(text(),'Add member')]"
        )

    def open_conclave(self):
        """Opens the first Conclave from dashboard"""
        try:
            conclave = self.wait.until(EC.element_to_be_clickable(self.conclave_card))
            conclave.click()
            print("✅ Conclave opened successfully.")
        except Exception as e:
            print("❌ Failed to open Conclave:", e)

    def add_member(self, email):
        """Adds a member by email in popup"""
        try:
            # Click 'Add people' button
            add_btn = self.wait.until(EC.element_to_be_clickable(self.add_people_btn))
            add_btn.click()
            print("👥 Clicked 'Add people'")

            # Type email
            email_input = self.wait.until(EC.visibility_of_element_located(self.member_input))
            email_input.clear()
            email_input.send_keys(email)
            print(f"📧 Entered email: {email}")

            # Select suggestion
            suggestion = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"(//ul[contains(@class,'divide-y')]/li/button//span[contains(text(),'{email}')])[1]")
                )
            )
            self.driver.execute_script("arguments[0].click();", suggestion)
            print("✅ Selected member from list.")

            time.sleep(1)

            # Click 'Add member' button
            final_add_btn = self.wait.until(EC.element_to_be_clickable(self.add_member_btn))
            self.driver.execute_script("arguments[0].click();", final_add_btn)
            print("🎉 Member added successfully!")

        except Exception as e:
            print("❌ Error while adding member:", e)
