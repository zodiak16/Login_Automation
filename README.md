# 🔐 Selenium Login Automation (Python - POM)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.0+-green.svg)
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
- [Project Structure](#-project-structure)
- [Test Scenario](#-test-scenario)
- [Configuration](#-configuration)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)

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
- 🌐 Support for Edge and Chrome browsers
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
git clone <repository-url>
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

### Run simple test

```bash
python test_login.py
```

### Use Chrome instead of Edge

Open `test_login.py` and change the following lines:

```python
# Instead of this:
from selenium.webdriver.edge.service import Service
service = Service(executable_path="msedgedriver.exe")
driver = webdriver.Edge(service=service)

# Use this:
from selenium.webdriver.chrome.service import Service
service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)

# Or for Selenium 4+ (without Service):
driver = webdriver.Chrome()
```

### Use in your own code

```python
from selenium import webdriver
from login_page import LoginPage

# Setup driver
driver = webdriver.Chrome()  # or Edge()
driver.get("https://play2.automationcamp.ir/index.html")

# Use LoginPage
login_page = LoginPage(driver)
login_page.login("username", "password")

# Close driver
driver.quit()
```

---

## 📁 Project Structure

```
selenium_login_pom/
│
├── login_page.py          # Page Object Model class for login page
├── test_login.py          # Main test file
├── requirements.txt       # Project dependencies
├── README.md             # Project documentation
└── .gitignore            # Files ignored by Git
```

### File Descriptions

| File | Description |
|------|-------------|
| `login_page.py` | Contains `LoginPage` class with locators and methods related to login page |
| `test_login.py` | Test script that executes the login scenario |
| `requirements.txt` | List of required Python packages |
| `.gitignore` | Files and folders that should not be committed to Git |

---

## 🧪 Test Scenario

This project executes the following scenario:

1. ✅ Open login page
2. ✅ Enter username
3. ✅ Enter password
4. ✅ Click login button
5. ✅ Wait 3 seconds (to see the result)
6. ✅ Close browser

### Test Website

🌐 **URL**: https://play2.automationcamp.ir/index.html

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

**Problem**: Selenium module not found

**Solution**:
```bash
pip install selenium
# or
pip install -r requirements.txt
```



## 👨‍💻 Author

**Automation Project**

- GitHub: [@Amirhosein-Shahabi](https://github.com/zodiak16)



<div align="center">

**Made with ❤️ for the developer community**

[⬆ Back to top](#-selenium-login-automation-python---pom)

</div>
