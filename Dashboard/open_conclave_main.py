
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Login import LoginPage
from open_conclave import OpenConclave
from selenium.webdriver.common.by import By
import time


def test_open_conclave_and_send_message():
    """Full test: Login → Open Conclave → Send Message → Verify"""
    
    # Step 1: Launch Browser
    driver = webdriver.Chrome()
    driver.get("https://web.conclavity.com")
    driver.maximize_window()
    print("🚀 Browser launched successfully")

    wait = WebDriverWait(driver, 20)

    # Step 2: Perform Login
    login_page = LoginPage(driver)
    login_page.login("user1@no-where-exist.com", "1234")

    # Wait until Home page is loaded
    try:
        wait.until(EC.presence_of_element_located((By.XPATH, "//p[contains(text(),'Conclave')]")))
        print("🏠 Home page loaded successfully")
    except:
        print("⚠️ Home page not detected — login may have failed")

    # Step 3: Open Conclave & Send Message
    try:
        conclave_name = "QA_Test_Conclave"
        page = OpenConclave(driver)

        # Call the reusable functions from OpenConclave class
        page.open_conclave(conclave_name)
        page.send_message("Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test! Hello Automation Test!")
        page.verify_message_sent("Hello Automation Test!")
        print("✅ Message sent and verified successfully!")

    except Exception as e:
        print(f"❌ Test failed: {e}")

    finally:
        time.sleep(3)
        driver.quit()
        print("🎯 Browser closed. Test completed!")


if __name__ == "__main__":
    test_open_conclave_and_send_message()

