from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class NavigationPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        # Sidebar buttons
        self.messages_button = (By.XPATH, "//span[text()='Messages']")
        self.draft_button = (By.XPATH, "//span[text()='Drafts']")
        self.saved_button = (By.XPATH, "//span[text()='Saved']")
        self.media_button = (By.XPATH, "//span[text()='Media']")

    def click_and_return_to_messages(self, locator, name):
        """Click section -> verify -> return to Messages"""
        try:
            # Click section
            btn = self.wait.until(EC.element_to_be_clickable(locator))
            btn.click()
            print(f"✅ Clicked on {name}")
            time.sleep(2)

            # Now go back to Messages
            messages_btn = self.wait.until(EC.element_to_be_clickable(self.messages_button))
            messages_btn.click()
            print(f"🔙 Returned to Messages from {name}")
            time.sleep(2)

        except Exception as e:
            print(f"❌ Error while navigating {name}:", e)

    def test_navigation_and_settings(self):
        try:
            # Go to each section, then come back to Messages
            self.click_and_return_to_messages(self.draft_button, "Drafts")
            self.click_and_return_to_messages(self.saved_button, "Saved")
            self.click_and_return_to_messages(self.media_button, "Media")

        except Exception as e:
            print("❌ Error during navigation test:", e)

