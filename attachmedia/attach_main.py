from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from Login import LoginPage
from attach_media import UploadDocxAction
import time
import os

def test_upload_docx():
    """Login → Open Conclave → Attach Document (DOCX)"""

    driver = webdriver.Chrome()
    driver.get("https://preprod-web.conclavity.com")
    driver.maximize_window()
    print("🚀 Browser launched successfully")

    wait = WebDriverWait(driver, 20)

    # ✅ Step 1: Login
    login_page = LoginPage(driver)
    login_page.login("user1@no-where-exist.com", "1234")

    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(text(),'Conclave')]")))
        print("🏠 Home page loaded successfully")
    except:
        print("⚠️ Home page not detected — login may have failed")

    try:
        # ✅ Step 2: Open Conclave
        conclave_name = "Chatbot Testing"
        page = UploadDocxAction(driver)
        page.open_conclave(conclave_name)

        # ✅ Step 3: Upload DOCX file automatically
        project_root = os.path.dirname(os.path.abspath(__file__))
        docx_file_path = os.path.join(project_root, "attach_media", "document", "CN Report.docx")
        page.upload_docx_direct(docx_file_path)

    except Exception as e:
        print(f"❌ Test failed: {e}")

    finally:
        time.sleep(4)
        driver.quit()
        print("🎯 Browser closed successfully!")


if __name__ == "__main__":
    test_upload_docx()
