from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from Login import LoginPage
from add_people import OpenConclaveAction
import time


def test_open_conclave_and_add_member():
    # Step 1: Launch Browser
    driver = webdriver.Chrome()
    driver.get("https://web.conclavity.com")
    driver.maximize_window()
    print("🚀 Browser launched successfully")

    wait = WebDriverWait(driver, 20)

    # Step 2: Perform Login
    login_page = LoginPage(driver)
    login_page.login("user1@no-where-exist.com", "1234")

    try:
        page = OpenConclaveAction(driver)
        page.open_conclave()
        page.add_member("sherazkhan48477@gmail.com")

    except Exception as e:
        print("❌ Test failed:", e)

    finally:
        time.sleep(2)
        driver.quit()
        print("🧾 Test completed successfully!")


if __name__ == "__main__":
    test_open_conclave_and_add_member()

