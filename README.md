# OrangeHRM Selenium Automation Project

[![Run Selenium Tests](https://github.com/aamina0093/orangehrm-selenium-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/aamina0093/orangehrm-selenium-automation/actions/workflows/tests.yml)

A Selenium automation testing project built on the OrangeHRM demo website.
It uses Python, Pytest and Selenium to automate **10 test cases** across the
Login, Employee and Leave modules, and runs automatically on every push using
a GitHub Actions CI pipeline.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Framework:** Pytest
- **Automation Tool:** Selenium WebDriver
- **Browser:** Google Chrome
- **Design Pattern:** Page Object Model (POM)
- **Reporting:** pytest-html
- **CI/CD:** GitHub Actions

---

## 📁 Project Structure

```
orangehrm-selenium-automation/
│
├── .github/
│   └── workflows/
│       └── tests.yml        # CI pipeline (runs tests on every push)
│
├── pages/
│   ├── __init__.py
│   ├── login_page.py        # Page object for Login page
│   └── dashboard_page.py    # Page object for Dashboard page
│
├── tests/
│   ├── __init__.py
│   ├── test_login.py        # Login & logout test cases
│   ├── test_employee.py     # Employee module test cases
│   └── test_leave.py        # Leave module test cases
│
├── conftest.py              # Browser setup/teardown + screenshot on failure
├── pytest.ini               # Pytest default options
├── requirements.txt         # Project dependencies
├── .gitignore               # Files Git should ignore
└── README.md                # Project documentation
```

---

## ✅ Test Cases Covered (10 total)

### Login Module (4)
- Valid login with correct credentials
- Invalid login with wrong credentials
- Blank login (empty fields validation)
- Logout functionality

### Employee Module (3)
- Navigate to Employee List
- Search employee by name
- Verify employee list has records

### Leave Module (3)
- Navigate to Leave module
- Verify Leave page loads
- Search leave records

---

## ✨ Key Features

- **Page Object Model:** locators and page actions are kept separate from test logic
- **Explicit waits:** `WebDriverWait` is used instead of fixed sleeps wherever possible
- **Pytest fixture:** one `driver` fixture opens and closes Chrome for every test
- **Screenshot on failure:** a failed test saves a screenshot to the `screenshots/` folder
- **HTML report:** a `report.html` file is generated after every run
- **Headless mode for CI:** Chrome runs without a screen when `HEADLESS=true` is set

---

## ⚙️ Setup & Installation

1. **Clone the repository**
   ```
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create and activate a virtual environment (recommended)**
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```
   python -m pip install -r requirements.txt
   ```

4. **Make sure Google Chrome is installed** on your system.
   Selenium 4 manages ChromeDriver automatically, so no manual driver setup is needed.

---

## ▶️ How to Run Tests

`pytest.ini` already adds verbose output and the HTML report, so this is enough:

```
python -m pytest
```

**Run a specific test file:**
```
python -m pytest tests/test_login.py
```

**Run in headless mode (no browser window), like CI does:**
```
$env:HEADLESS="true"; python -m pytest      # PowerShell
```

After a run, open `report.html` in your browser to see the results.
Screenshots of any failed tests are saved in the `screenshots/` folder.

---

## 🔄 CI/CD Pipeline

The workflow in `.github/workflows/tests.yml` runs automatically on every push
and pull request to `main`. You can also start it manually from the **Actions** tab.

**What the pipeline does:**
1. Starts a fresh Ubuntu machine
2. Checks out the code
3. Installs Python 3.12
4. Installs dependencies from `requirements.txt`
5. Runs all tests in headless Chrome
6. Uploads `report.html` and failure screenshots as a downloadable **test-report** artifact

**To see the report:** open the **Actions** tab, click a run, and download
**test-report** from the Artifacts section at the bottom of the page.

---

## 🌐 Website Under Test

**URL:** https://opensource-demo.orangehrmlive.com  
**Demo Credentials (public):**  
- Username: `Admin`  
- Password: `admin123`

> The demo site is a shared public server, so it can occasionally be slow.
> If a test fails with a timeout, re-run it before investigating further.

---

## 👤 Author

Built as a learning project to practice Selenium automation testing and CI/CD.
