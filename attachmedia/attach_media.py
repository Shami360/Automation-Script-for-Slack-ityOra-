from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os

class UploadDocxAction:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_conclave(self, conclave_name):
        """Open existing Conclave by name"""
        conclave_xpath = f"//p[contains(text(),'{conclave_name}')]"
        conclave = self.wait.until(EC.element_to_be_clickable((By.XPATH, conclave_xpath)))
        conclave.click()
        print(f"📂 Opened existing Conclave: {conclave_name}")
        time.sleep(2)

    def upload_docx_direct(self, file_path):
        """Bypass Windows dialog and upload DOCX directly"""
        try:
            # 1️⃣ Click attach icon 📎
            attach_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Attach Files']"))
            )
            attach_btn.click()
            print("📎 Attach button clicked.")
            time.sleep(1)

            # 2️⃣ Click Document option
            doc_option = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Document')]"))
            )
            doc_option.click()
            print("📄 'Document' option selected.")
            time.sleep(1)

            # 3️⃣ Find hidden file input
            file_input = self.wait.until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
            )

            # 4️⃣ Send file path directly to <input>
            abs_path = os.path.abspath(file_path)
            file_input.send_keys(abs_path)
            print(f"📤 DOCX file '{os.path.basename(abs_path)}' uploaded successfully!")

            time.sleep(4)
        except Exception as e:
            print(f"❌ Error while uploading DOCX file: {e}")
