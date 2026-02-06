# Error Handling Guide

## Overview

This project implements comprehensive error handling throughout the automation testing framework. All custom exceptions inherit from `HyreNetTestException` for consistent error management.

## Custom Exceptions

### Exception Hierarchy

```
HyreNetTestException (Base)
├── WebDriverException
├── ElementNotFoundException
├── TimeoutException
├── NavigationException
├── LoginException
├── AssessmentException
├── ValidationException
└── ConfigurationException
```

## Usage Examples

### 1. WebDriver Exceptions

```python
from src.utils.exceptions import WebDriverException
from src.utils.driver_factory import DriverFactory

try:
    driver = DriverFactory.create_driver()
except WebDriverException as e:
    logger.error(f"Failed to create driver: {e}")
    # Handle driver creation failure
```

### 2. Element Not Found Exceptions

```python
from src.utils.exceptions import ElementNotFoundException

try:
    element = page.find_element((By.ID, "element_id"))
except ElementNotFoundException as e:
    logger.error(f"Element not found: {e}")
    # Take screenshot and fail gracefully
```

### 3. Timeout Exceptions

```python
from src.utils.exceptions import TimeoutException

try:
    element = wait_helper.wait_for_element_clickable(driver, locator)
except TimeoutException as e:
    logger.error(f"Element wait timed out: {e}")
    # Screenshot and retry logic
```

### 4. Login Exceptions

```python
from src.utils.exceptions import LoginException

try:
    login_page.login(email, password)
except LoginException as e:
    logger.error(f"Login failed: {e}")
    # Handle login failure
```

### 5. Assessment Exceptions

```python
from src.utils.exceptions import AssessmentException

try:
    assessment_page.create_assessment(title, desc, questions)
except AssessmentException as e:
    logger.error(f"Assessment creation failed: {e}")
    # Handle assessment failure
```

### 6. Validation Exceptions

```python
from src.utils.exceptions import ValidationException

try:
    if not email:
        raise ValidationException("Email is required")
except ValidationException as e:
    logger.error(f"Validation failed: {e}")
```

## Error Handling Best Practices

### 1. Try-Catch-Log Pattern

```python
try:
    # Perform action
    self.click_element(locator)
except ElementNotFoundException as e:
    logger.error(f"Failed to click element: {e}")
    raise  # Re-raise if needed
```

### 2. Specific Exception Handling

```python
try:
    result = operation()
except ElementNotFoundException:
    # Handle element issues
    pass
except TimeoutException:
    # Handle timeout issues
    pass
except Exception as e:
    # Handle unexpected exceptions
    logger.error(f"Unexpected error: {e}")
```

### 3. Graceful Degradation

```python
try:
    driver.save_screenshot(path)
except Exception as e:
    logger.warning(f"Screenshot failed, continuing test: {e}")
    # Continue execution
```

### 4. Resource Cleanup

```python
drv = None
try:
    drv = create_driver()
    # Use driver
except Exception as e:
    logger.error(f"Error occurred: {e}")
finally:
    if drv:
        drv.quit()  # Always cleanup
```

## Logging Integration

All exceptions are automatically logged with:
- Error level severity
- Descriptive messages
- Stack traces (when needed)
- Timestamps

### Log Example

```
2026-02-06 10:15:30 - login_page - ERROR - Login failed: Element not found
2026-02-06 10:15:31 - test_login - ERROR - Failed to click element: Stale element reference
```

## Retry Mechanisms

### Stale Element Handling

```python
def click_element(self, locator):
    try:
        element = WaitHelper.wait_for_element_clickable(self.driver, locator)
        element.click()
    except StaleElementReferenceException:
        logger.warning(f"Stale element, retrying...")
        element = WaitHelper.wait_for_element_clickable(self.driver, locator)
        element.click()
```

### Retry Decorator

```python
from functools import wraps

def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    logger.warning(f"Attempt {attempt + 1} failed, retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3)
def click_element(self, locator):
    element = WaitHelper.wait_for_element_clickable(self.driver, locator)
    element.click()
```

## Test Failure Scenarios

### Scenario 1: Element Not Found

```
Expected: Element with ID "submit-btn" found
Actual: ElementNotFoundException raised
Action: Screenshot captured, test failed with detailed message
```

### Scenario 2: WebDriver Creation Failed

```
Expected: Chrome WebDriver created
Actual: WebDriverException raised
Action: Test setup fails, all tests in suite skipped
```

### Scenario 3: Login Timeout

```
Expected: Login completed within 15 seconds
Actual: TimeoutException raised after 15 seconds
Action: Screenshot captured, test failed, next test should start fresh
```

### Scenario 4: Invalid Input

```
Expected: Email required for login
Actual: ValidationException raised
Action: Test fails early with clear message before attempting login
```

## Error Recovery Strategies

### 1. Implicit Wait (Default Wait on Every Find)
- Set in conftest.py
- Automatically waits for element presence
- Helps with slow-loading elements

### 2. Explicit Wait (On-Demand Wait)
- Used by WaitHelper class
- Configurable timeout
- Better control over waiting

### 3. Screenshot on Failure
- Automatic capture via pytest hooks
- Saved to `screenshots/` directory
- Helps debug test failures

### 4. Detailed Logging
- Every action logged
- All errors logged with context
- Logs saved to `logs/` directory

## Troubleshooting Common Errors

### WebDriverException: 'chrome' driver not found
**Solution**: Install webdriver-manager or Selenium WebDriver for Chrome
```bash
pip install webdriver-manager
```

### ElementNotFoundException: Element not found
**Solution**: 
- Verify element locator is correct
- Wait for element to load using explicit waits
- Check if element is on another frame/window

### TimeoutException: Element wait timed out
**Solution**:
- Increase timeout in config.py
- Check network connectivity
- Verify element visibility conditions

### StaleElementReferenceException: Stale element
**Solution**:
- Element was re-rendered on page
- Re-find element after page update
- Use robust locators (avoid XPath position-based)

## Configuration for Error Handling

In `src/config/config.py`:

```python
# Timeout for explicit waits
EXPLICIT_WAIT = 15

# Timeout for implicit waits
IMPLICIT_WAIT = 10

# Retry attempts for flaky tests
MAX_RETRY_ATTEMPTS = 3

# Screenshot on test failure
SCREENSHOT_ON_FAILURE = True
```

## Monitoring and Reporting

### Error Report Generation

```python
# Automatic HTML report includes:
# - Test name
# - Pass/Fail status
# - Error message
# - Screenshot (if failed)
# - Duration
```

### Manual Error Analysis

1. Check `logs/test_*.log` for detailed execution logs
2. Review screenshots in `screenshots/` for visual evidence
3. Check HTML report at `reports/test_report.html`
4. Document bugs in `docs/BUG_REPORT.xlsx`

## Best Practices Summary

✅ **DO:**
- Use specific exception classes
- Log all errors with context
- Take screenshots on failure
- Implement retry mechanisms
- Always cleanup resources
- Document error scenarios

❌ **DON'T:**
- Use bare `except:` clauses
- Ignore exceptions silently
- Leave resources open on error
- Use generic error messages
- Skip error logging
- Assume elements will load

---

**Last Updated**: February 6, 2026
