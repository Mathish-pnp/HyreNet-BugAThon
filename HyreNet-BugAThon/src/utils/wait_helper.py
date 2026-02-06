from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException as SeleniumTimeoutException, NoSuchElementException
from src.config.config import Config
from src.utils.logger import TestLogger
from src.utils.exceptions import TimeoutException as CustomTimeoutException, ElementNotFoundException

logger = TestLogger.get_logger(__name__)


class WaitHelper:
    """Helper class for explicit waits"""
    
    @staticmethod
    def wait_for_element_presence(driver, locator, timeout=None):
        """Wait for element to be present in DOM"""
        if timeout is None:
            timeout = Config.EXPLICIT_WAIT
        
        try:
            wait = WebDriverWait(driver, timeout)
            element = wait.until(EC.presence_of_element_located(locator))
            logger.info(f"Element found: {locator}")
            return element
        except SeleniumTimeoutException as e:
            error_msg = f"Timeout waiting for element presence: {locator}"
            logger.error(error_msg)
            raise CustomTimeoutException(error_msg) from e
        except NoSuchElementException as e:
            error_msg = f"Element not found: {locator}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
        except Exception as e:
            error_msg = f"Error waiting for element {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    @staticmethod
    def wait_for_element_visibility(driver, locator, timeout=None):
        """Wait for element to be visible"""
        if timeout is None:
            timeout = Config.EXPLICIT_WAIT
        
        try:
            wait = WebDriverWait(driver, timeout)
            element = wait.until(EC.visibility_of_element_located(locator))
            logger.info(f"Element visible: {locator}")
            return element
        except SeleniumTimeoutException as e:
            error_msg = f"Timeout waiting for element visibility: {locator}"
            logger.error(error_msg)
            raise CustomTimeoutException(error_msg) from e
        except NoSuchElementException as e:
            error_msg = f"Element not visible or not found: {locator}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
        except Exception as e:
            error_msg = f"Error waiting for element visibility {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    @staticmethod
    def wait_for_element_clickable(driver, locator, timeout=None):
        """Wait for element to be clickable"""
        if timeout is None:
            timeout = Config.EXPLICIT_WAIT
        
        try:
            wait = WebDriverWait(driver, timeout)
            element = wait.until(EC.element_to_be_clickable(locator))
            logger.info(f"Element clickable: {locator}")
            return element
        except SeleniumTimeoutException as e:
            error_msg = f"Timeout waiting for element to be clickable: {locator}"
            logger.error(error_msg)
            raise CustomTimeoutException(error_msg) from e
        except NoSuchElementException as e:
            error_msg = f"Element not clickable or not found: {locator}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
        except Exception as e:
            error_msg = f"Error waiting for element clickable {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
