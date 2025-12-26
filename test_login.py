import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from login_page import LoginPage

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--log-level=3")

    driver = webdriver.Chrome(options=options)
    driver.get("https://play2.automationcamp.ir/index.html")

    yield driver
    driver.quit()

def test_login_success(driver):
    login_page = LoginPage(driver)
    wait = WebDriverWait(driver, 10)

    login_page.login("test", "test")

    success_message = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h2[normalize-space()='Login Successful :)']")
        )
    )

    assert success_message.is_displayed(), "Login was not successful"
