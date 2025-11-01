from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
import time

class OpenConclave:
    def __init__(self, driver):
        self.driver = driver

    def open_conclave(self, conclave_name):
        """Open existing Conclave by name"""
        conclave_xpath = f"//p[contains(text(),'{conclave_name}')]"
        conclave = self.driver.find_element(By.XPATH, conclave_xpath)
        conclave.click()
        print(f"📂 Opened existing Conclave: {conclave_name}")
        time.sleep(3)

    def send_message(self, message_text):
        message_box = self.driver.find_element(By.XPATH, "//textarea[@placeholder='Type a message...']")
        message_box.send_keys(message_text)
        message_box.send_keys(Keys.ENTER)
        print(f"💬 Sent message: {message_text}")
        time.sleep(2)

    def verify_message_sent(self, message_text):
        messages = self.driver.find_elements(By.XPATH, "//div[contains(@class,'message')]//p")
        if any(message_text in msg.text for msg in messages):
            print("✅ Message appeared instantly in chat window")
        else:
            print("❌ Message not visible in chat window")

