# HyreNet BugAThon - Automation Testing Project

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-green.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/selenium-4.15.2-red.svg)](https://www.selenium.dev/)

## Project Overview

This project is part of the HyreNet BugAThon - Quality Assurance Automation Challenge. It implements automated test cases using Selenium WebDriver in Python to identify and report bugs in the HyreNet AI-powered assessment application.

**Objective**: Discover and meticulously document bugs across the HyreNet platform's assessment creation, template management, test creation, and scheduling features.

## Project Features

- ✅ **Page Object Model (POM)** - Maintainable and scalable test structure
- ✅ **Pytest Framework** - Comprehensive testing with HTML reports
- ✅ **Parallel Execution** - Run tests concurrently for faster feedback
- ✅ **Explicit Waits** - Robust element detection and interaction
- ✅ **Screenshot Capture** - Automatic screenshots on test failure
- ✅ **Detailed Logging** - Complete test execution logs
- ✅ **Hybrid Framework** - Combines data-driven and keyword-driven approaches
- ✅ **CI/CD Ready** - Jenkins integration support

## Technology Stack

| Component | Version | Purpose |
|-----------|---------|---------|
| Python | 3.8+ | Programming language |
| Selenium | 4.15.2 | Browser automation |
| Pytest | 7.4.3 | Testing framework |
| pytest-html | 4.1.1 | HTML test reporting |
| python-dotenv | 1.0.0 | Environment configuration |
| openpyxl | 3.11.0 | Excel bug reporting |

## Project Structure

```
HyreNet-BugAThon/
├── src/
│   ├── config/
│   │   ├── config.py           # Configuration settings
│   │   └── __init__.py
│   ├── pages/
│   │   ├── base_page.py        # Base page object model
│   │   ├── login_page.py       # Login page object
│   │   ├── dashboard_page.py   # Dashboard page object
│   │   ├── assessment_page.py  # Assessment page object
│   │   └── __init__.py
│   ├── tests/
│   │   ├── test_login.py       # Login test cases
│   │   ├── test_assessment.py  # Assessment test cases
│   │   ├── test_dashboard.py   # Dashboard & template test cases
│   │   └── __init__.py
│   └── utils/
│       ├── driver_factory.py   # WebDriver factory
│       ├── logger.py           # Custom logging
│       ├── screenshot_helper.py # Screenshot utility
│       ├── wait_helper.py      # Explicit wait operations
│       └── __init__.py
├── test_data/
│   ├── test_credentials.json   # Test data for auth
│   └── assessment_data.json    # Assessment test data
├── reports/
│   └── test_report.html        # HTML test report (generated)
├── screenshots/                # Failure screenshots
├── docs/
│   ├── BUG_REPORT.xlsx         # Bug report template
│   ├── RTM.xlsx                # Requirement Traceability Matrix
│   └── TEST_CASES.xlsx         # Test case documentation
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD
├── conftest.py                 # Pytest fixtures and hooks
├── pytest.ini                  # Pytest configuration
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Chrome/Firefox/Edge browser (latest version)
- WebDriver for your browser (auto-managed by webdriver-manager)
- Git (for version control)

## Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/HyreNet-BugAThon.git
cd HyreNet-BugAThon
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your credentials
```

### 5. Download WebDriver
WebDriver is automatically managed by webdriver-manager. No manual installation needed.

## Configuration

### .env File
Create a `.env` file in the root directory:

```env
# HyreNet Credentials
EMAIL=hyrenet+bugathon@guvi.in
PASSWORD=hyrenettest@123

# Browser Configuration
BROWSER=chrome
HEADLESS=false

# Execution Settings
PARALLEL_EXECUTION=false
```

### Browser Options
- **Supported Browsers**: Chrome, Firefox, Edge
- **Headless Mode**: Set `HEADLESS=true` for headless execution
- **Window Size**: Configurable in `src/config/config.py`

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test Class
```bash
pytest src/tests/test_login.py::TestLoginPositive
```

### Run Tests with Specific Marker
```bash
# Positive tests only
pytest -m positive

# Negative tests only
pytest -m negative

# Critical tests
pytest -m critical
```

### Run Tests in Verbose Mode
```bash
pytest -v
```

### Run Tests with HTML Report
```bash
pytest --html=reports/test_report.html --self-contained-html
```

### Run with Headless Browser
```bash
HEADLESS=true pytest
```

### Run Multiple Tests with Parallelization
```bash
pytest -n auto
```

## Test Coverage

### Test Scenarios Covered

#### Login Functionality (6 tests)
- ✓ Valid credentials
- ✓ Invalid email format
- ✓ Empty email field
- ✓ Empty password field
- ✓ Incorrect credentials
- ✓ SQL injection attempts

#### Assessment Management (4 tests)
- ✓ Create assessment with questions
- ✓ Create assessment without title (negative)
- ✓ Add multiple questions
- ✓ Special characters handling

#### Dashboard Features (6 tests)
- ✓ Dashboard loading
- ✓ Navigate to assessment creation
- ✓ Navigate to template creation
- ✓ Navigate to test creation
- ✓ Navigate to test scheduling
- ✓ Logout functionality

## Bug Reporting

### How to Report Bugs

1. **Identify the Bug**: Execute test cases and identify any failures
2. **Document Details**: Complete the bug report form with:
   - **Bug ID**: Auto-generated
   - **Title**: Clear, concise title
   - **Severity**: Critical, High, Medium, Low
   - **Steps to Reproduce**: Clear, numbered steps
   - **Expected Result**: What should happen
   - **Actual Result**: What actually happened
   - **Attachments**: Screenshots/videos

3. **Submit Report**: Add entry to `docs/BUG_REPORT.xlsx`

### Bug Severity Levels
- **Critical**: Application crashes, loss of data, security vulnerability
- **High**: Major functionality broken, workaround available
- **Medium**: Minor functional issue, usability problem
- **Low**: Cosmetic issue, needs documentation update

## Test Reports

After test execution, view the HTML report:
```bash
# Open report in browser
start reports/test_report.html  # Windows
open reports/test_report.html   # macOS
xdg-open reports/test_report.html  # Linux
```

## Continuous Integration

### GitHub Actions
Tests are automatically executed on push via GitHub Actions. Check `.github/workflows/ci.yml`.

### Jenkins Integration
1. Create Jenkins job
2. Configure Git repository
3. Add build step: `pytest --html=reports/test_report.html`
4. Archive test reports

## Best Practices

### Code Quality
- Follow PEP 8 style guidelines
- Use meaningful variable and method names
- Add docstrings to all methods
- Keep methods focused and single-purpose

### Test Design
- Write independent test cases
- Use descriptive test names
- Follow AAA pattern (Arrange, Act, Assert)
- Clean up after tests

### Maintenance
- Regularly update element locators
- Review and update test data
- Refactor duplicated code
- Monitor for flaky tests

## Troubleshooting

### Common Issues

#### WebDriver Not Found
```bash
# Solution: Clear cache and reinstall
pip cache purge
pip install -r requirements.txt --force-reinstall
```

#### Timeout Errors
```bash
# Increase timeout in src/config/config.py
EXPLICIT_WAIT = 20  # Default is 15
```

#### Test Failures Due to Element Not Found
1. Update locators in page objects
2. Add explicit waits
3. Check for dynamic element loading
4. Review test logs in `logs/` directory

## Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -am 'Add new feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Create Pull Request

## Terms & Conditions Compliance

✓ Project deadline: 72 hours
✓ Code is open-source
✓ Does not mention company name in code
✓ Confidentiality maintained
✓ Not for commercial use

## Documentation

- **Test Scenarios**: See `TEST_SCENARIOS.md`
- **Bug Reports**: See `docs/BUG_REPORT.xlsx`
- **RTM**: See `docs/RTM.xlsx`
- **Test Cases**: See `docs/TEST_CASES.xlsx`

## Support

For issues, questions, or suggestions:
1. Check existing issues: [GitHub Issues](https://github.com/yourusername/HyreNet-BugAThon/issues)
2. Create new issue with detailed information
3. Include test logs and screenshots

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Disclaimer

This project is created for the HyreNet BugAThon challenge. The HyreNet application and its content are proprietary. This code is intended solely for testing purposes during the hackathon period.

---

**Last Updated**: February 6, 2026
**Maintained By**: HyreNet BugAThon Participant
