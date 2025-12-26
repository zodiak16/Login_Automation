from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from login_page import LoginPage

options = Options()
options.add_argument("--disable-notifications")
options.add_argument("--log-level=3")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 10)

driver.get("https://play2.automationcamp.ir/index.html")

login_page = LoginPage(driver)
login_page.login("test", "test")

try:
    success_message = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h2[normalize-space()='Login Successful :)']")
        )
    )
    print(f"✅ {success_message.text}")

except:
    print("❌ Login Failed")

sleep(3)
driver.quit()
