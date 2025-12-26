# 🔐 Selenium Login Automation (Python - POM)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.0+-green.svg)
![Pytest](https://img.shields.io/badge/Pytest-Latest-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**A simple and professional automation project using Selenium and Page Object Model pattern**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Project Structure](#-project-structure)

</div>

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [Running Tests with Pytest](#-running-tests-with-pytest)
- [Project Structure](#-project-structure)
- [Test Scenario](#-test-scenario)
- [Output & Reports](#-output--reports)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)

---

## 🎯 About the Project

This project is a complete and simple example of test automation using **Selenium WebDriver** and the **Page Object Model (POM)** design pattern. The goal of this project is to demonstrate the proper implementation of POM for UI testing.

### 🎓 Why Page Object Model?

- ✅ **Reusability**: Page code is centralized in one place
- ✅ **Easy Maintenance**: UI changes are applied in only one file
- ✅ **Better Readability**: Tests become simple and understandable
- ✅ **Scalability**: Adding new pages is very easy

---

## ✨ Features

- 🚀 Clean and simple Page Object Model implementation
- 🧪 Pytest framework for test execution
- 📊 HTML test reports with pytest-html
- 🌐 Support for Chrome browser with optimized options
- ⏱️ WebDriverWait for reliable element interactions
- 📝 Clean and maintainable code
- 🔧 Standard project structure
- 📚 Complete documentation

---

## 📦 Prerequisites

Before starting, make sure you have installed:

- **Python 3.7+**
- **pip** (Python package manager)
- **Microsoft Edge** or **Google Chrome**
- **EdgeDriver** or **ChromeDriver** (Optional - Selenium 4+ manages automatically)

---

## 🛠️ Installation & Setup

### 1️⃣ Clone the project

```bash
git clone https://github.com/zodiak16/Login_Automation.git
cd selenium_login_pom
```

### 2️⃣ Create virtual environment (Optional but recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Download WebDriver (Only for Selenium 3.x)

If you're using Selenium 3.x, you need to download WebDriver manually:

- **EdgeDriver**: [Download here](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
- **ChromeDriver**: [Download here](https://chromedriver.chromium.org/)

> **Note**: Selenium 4+ automatically manages WebDriver and manual download is not required.

---

## 🚀 Usage

### Running Tests with Pytest

This project uses **pytest** as the testing framework. Here are the different ways to run tests:

#### Basic Test Execution

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest test_login.py

# Run specific test function
pytest test_login.py::test_login_success
```

#### Generate HTML Report

```bash
# Generate HTML report
pytest --html=report.html

# Generate HTML report with self-contained CSS
pytest --html=report.html --self-contained-html
```

#### Additional Pytest Options

```bash
# Run tests with detailed output
pytest -v -s

# Stop on first failure
pytest -x

# Run tests in parallel (requires pytest-xdist)
pytest -n auto

# Show print statements
pytest -s

# Run with markers (if you add markers later)
pytest -m smoke
```

### Test Structure

The test file uses pytest fixtures for driver management:

```python
@pytest.fixture
def driver():
    # Setup: Create and configure driver
    options = Options()
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(options=options)
    driver.get("https://play2.automationcamp.ir/index.html")
    
    yield driver  # Provide driver to test
    
    # Teardown: Close driver after test
    driver.quit()
```

### Use in Your Own Code

```python
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from login_page import LoginPage

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(options=options)
    driver.get("https://play2.automationcamp.ir/index.html")
    yield driver
    driver.quit()

def test_my_scenario(driver):
    login_page = LoginPage(driver)
    login_page.login("username", "password")
    # Your test assertions here
```

---

## 📁 Project Structure

```
selenium_login_pom/
│
├── login_page.py          # Page Object Model class for login page
├── test_login.py          # Pytest test file with fixtures
├── requirements.txt       # Project dependencies
├── README.md             # Project documentation
├── report.html            # HTML test report (generated after test run)
├── .gitignore            # Files ignored by Git
└── __pycache__/          # Python cache directory (auto-generated)
```

### File Descriptions

| File | Description |
|------|-------------|
| `login_page.py` | Contains `LoginPage` class with locators and methods related to login page |
| `test_login.py` | Pytest test file with fixtures and test functions |
| `requirements.txt` | List of required Python packages (selenium, pytest, pytest-html) |
| `report.html` | HTML test report generated by pytest-html plugin |
| `.gitignore` | Files and folders that should not be committed to Git |

---

## 🧪 Test Scenario

This project executes the following test scenario:

### Test: `test_login_success`

1. ✅ **Setup**: Create Chrome driver with optimized options (disable notifications, log level 3)
2. ✅ **Navigate**: Open the login page (https://play2.automationcamp.ir/index.html)
3. ✅ **Action**: Enter username "test"
4. ✅ **Action**: Enter password "test"
5. ✅ **Action**: Click login button
6. ✅ **Verification**: Wait for success message "Login Successful :)" to appear
7. ✅ **Assertion**: Verify that the success message is displayed
8. ✅ **Teardown**: Close browser automatically (handled by pytest fixture)

### Test Website

🌐 **URL**: https://play2.automationcamp.ir/index.html

### Test Implementation Details

- Uses **pytest fixtures** for driver lifecycle management
- Implements **WebDriverWait** for reliable element interactions
- Uses **explicit waits** instead of hard-coded sleep statements
- Automatically handles browser cleanup after each test

---

## 📊 Output & Reports

### HTML Test Report

After running tests with pytest-html, a detailed HTML report is generated that includes:

- ✅ **Test Summary**: Total tests, passed, failed, skipped
- ✅ **Test Results**: Detailed results for each test case
- ✅ **Execution Time**: Time taken for each test
- ✅ **Environment Info**: Python version, pytest version, platform details
- ✅ **Screenshots**: (Can be added with additional configuration)
- ✅ **Error Details**: Full stack traces for failed tests

### Generating Reports

```bash
# Basic HTML report
pytest --html=report.html

# Self-contained HTML report (includes CSS inline)
pytest --html=report.html --self-contained-html

# Report with additional metadata
pytest --html=report.html --self-contained-html --metadata "Browser" "Chrome"
```

### Viewing the Report

After test execution, open `report.html` in your web browser to view the detailed test results.

### Report Screenshot

<div align="center">

![Test Report](assets/Report.png)

*Example of HTML test report generated by pytest-html*

</div>

> **Note**: You can add your own screenshot of the report by placing it in the `assets/` folder and updating the path above.

### Report Features

| Feature | Description |
|---------|-------------|
| **Test Summary** | Overview of all test results at a glance |
| **Detailed Results** | Individual test case results with timestamps |
| **Environment Info** | System and Python environment details |
| **Error Logs** | Complete error messages and stack traces |
| **Execution Timeline** | Visual representation of test execution order |

### Customizing Reports

You can customize the HTML report by:

1. **Adding screenshots on failure**:
   ```python
   @pytest.hookimpl(tryfirst=True, hookwrapper=True)
   def pytest_runtest_makereport(item, call):
       outcome = yield
       rep = outcome.get_result()
       if rep.when == "call" and rep.failed:
           # Take screenshot
           driver = item.funcargs['driver']
           driver.save_screenshot("screenshot.png")
   ```

2. **Adding custom metadata**:
   ```bash
   pytest --html=report.html --metadata "Author" "Your Name"
   ```

---

## ⚙️ Configuration

### Change Locators

If page elements have changed, you can modify locators in `login_page.py`:

```python
class LoginPage:
    # Locators
    username_input = (By.XPATH, "//input[@id='uname']")  # Change this
    password_input = (By.XPATH, "//input[@id='pwd']")    # Change this
    login_button   = (By.XPATH, "//input[@value='Login']")  # Change this
```

### Use Different Selectors

```python
# ID
username_input = (By.ID, "uname")

# Name
username_input = (By.NAME, "username")

# CSS Selector
username_input = (By.CSS_SELECTOR, "#uname")

# Class Name
username_input = (By.CLASS_NAME, "input-field")
```

---

## 🔧 Troubleshooting

### ❌ `WebDriverException` Error

**Problem**: WebDriver not found

**Solution**:
- Make sure Edge/Chrome is installed
- For Selenium 4+, WebDriver is managed automatically
- For Selenium 3.x, check the path of `msedgedriver.exe` or `chromedriver.exe`

### ❌ `NoSuchElementException` Error

**Problem**: Page element not found

**Solution**:
- Check locators in `login_page.py`
- Make sure the page is fully loaded
- Use `time.sleep()` or `WebDriverWait`

### ❌ `ModuleNotFoundError` Error

**Problem**: Selenium or pytest module not found

**Solution**:
```bash
pip install -r requirements.txt
# This will install selenium, pytest, and pytest-html
```

### ❌ `pytest: command not found`

**Problem**: pytest is not installed or not in PATH

**Solution**:
```bash
pip install pytest pytest-html
# Or make sure virtual environment is activated
```

### ❌ Test passes but no HTML report generated

**Problem**: Report file not created

**Solution**:
- Make sure you run pytest with `--html=report.html` flag
- Check if you have write permissions in the directory
- Verify pytest-html is installed: `pip list | grep pytest-html`



## 📦 Dependencies

This project requires the following Python packages:

- **selenium**: WebDriver automation framework
- **pytest**: Testing framework
- **pytest-html**: HTML report plugin for pytest

Install all dependencies with:
```bash
pip install -r requirements.txt
```

---

## 👨‍💻 Author

**Amirhosein Shahabi**

- GitHub: [@Amirhosein-Shahabi](https://github.com/zodiak16)



<div align="center">

**Made with ❤️ for the developer community**

[⬆ Back to top](#-selenium-login-automation-python---pom)

</div>
