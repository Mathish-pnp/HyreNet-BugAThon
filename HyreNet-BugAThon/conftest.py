import pytest
import os
from src.utils.driver_factory import DriverFactory
from src.utils.logger import TestLogger
from src.utils.screenshot_helper import ScreenshotHelper
from src.utils.exceptions import WebDriverException

logger = TestLogger.get_logger(__name__)


@pytest.fixture(scope="function")
def driver():
    """Create a WebDriver instance for each test"""
    drv = None
    try:
        logger.info("Setting up WebDriver")
        drv = DriverFactory.create_driver()
        drv.implicitly_wait(10)
        logger.info("WebDriver setup completed successfully")
        yield drv
    except WebDriverException as e:
        logger.error(f"Failed to create WebDriver: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during WebDriver setup: {str(e)}")
        raise
    finally:
        if drv:
            try:
                logger.info("Tearing down WebDriver")
                drv.quit()
                logger.info("WebDriver teardown completed")
            except Exception as e:
                logger.error(f"Error during WebDriver teardown: {str(e)}")


@pytest.fixture(scope="function")
def take_screenshot(driver):
    """Fixture for taking screenshots"""
    def screenshot(test_name="screenshot"):
        try:
            path = ScreenshotHelper.take_screenshot(driver, test_name)
            logger.info(f"Screenshot saved: {path}")
            return path
        except Exception as e:
            logger.error(f"Failed to take screenshot: {str(e)}")
            return None
    
    return screenshot


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook for taking screenshots on test failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.failed and "driver" in item.fixturenames:
        try:
            driver = item.funcargs.get("driver")
            if driver:
                test_name = item.name
                ScreenshotHelper.take_screenshot(driver, f"{test_name}_FAILED")
                logger.error(f"Test failed: {test_name}. Screenshot taken.")
        except Exception as e:
            logger.error(f"Error capturing failure screenshot: {str(e)}")
