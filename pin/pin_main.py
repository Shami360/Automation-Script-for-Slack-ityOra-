from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from Login import LoginPage
from pin_msg import SendAndPinAction
import time


def test_pin_static_message():
    """Login → Open Conclave → Pin existing message by static ID"""

    # Launch browser
    driver = webdriver.Chrome()
    driver.get("https://web.conclavity.com")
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
        conclave_name = "QA_Test_Conclave"
        page = SendAndPinAction(driver)
        page.open_conclave(conclave_name)

        # ✅ Step 3: Pin existing message using static ID
        static_message_id = "2b51c6f0-edec-45cc-a2d5-0ba9f004ff88"  # replace with your message ID
        static_message_text = "Pin by Ahtisham Shami"  # optional for verification
        page.pin_static_message(static_message_id, static_message_text)

    except Exception as e:
        print(f"❌ Test failed: {e}")

    finally:
        time.sleep(4)
        driver.quit()
        print("🎯 Browser closed. Test completed!")


if __name__ == "__main__":
    test_pin_static_message()
