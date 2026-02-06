from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from src.utils.logger import TestLogger
from src.utils.wait_helper import WaitHelper
from src.utils.exceptions import ElementNotFoundException, NavigationException

logger = TestLogger.get_logger(__name__)


class BasePage:
    """Base page class for all pages in the application"""
    
    def __init__(self, driver):
        self.driver = driver
    
    def find_element(self, locator):
        """Find a single element"""
        try:
            element = self.driver.find_element(*locator)
            logger.info(f"Element found: {locator}")
            return element
        except NoSuchElementException as e:
            error_msg = f"Element not found: {locator}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
        except Exception as e:
            error_msg = f"Failed to find element {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    def find_elements(self, locator):
        """Find multiple elements"""
        try:
            elements = self.driver.find_elements(*locator)
            logger.info(f"Found {len(elements)} elements with locator: {locator}")
            return elements
        except Exception as e:
            error_msg = f"Failed to find elements {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    def click_element(self, locator):
        """Click on an element"""
        try:
            element = WaitHelper.wait_for_element_clickable(self.driver, locator)
            element.click()
            logger.info(f"Clicked on element: {locator}")
        except StaleElementReferenceException:
            logger.warning(f"Stale element, retrying click: {locator}")
            element = WaitHelper.wait_for_element_clickable(self.driver, locator)
            element.click()
        except Exception as e:
            error_msg = f"Failed to click on element {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    def send_keys(self, locator, text):
        """Send text to an input element"""
        try:
            if not text:
                logger.warning(f"Empty text provided for element: {locator}")
            element = WaitHelper.wait_for_element_presence(self.driver, locator)
            element.clear()
            element.send_keys(text)
            logger.info(f"Entered text in element: {locator}")
        except StaleElementReferenceException:
            logger.warning(f"Stale element, retrying send_keys: {locator}")
            element = WaitHelper.wait_for_element_presence(self.driver, locator)
            element.clear()
            element.send_keys(text)
        except Exception as e:
            error_msg = f"Failed to send keys to element {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    def get_element_text(self, locator):
        """Get text from an element"""
        try:
            element = WaitHelper.wait_for_element_presence(self.driver, locator)
            text = element.text
            logger.info(f"Retrieved text from element {locator}: {text}")
            return text
        except Exception as e:
            error_msg = f"Failed to get text from element {locator}: {str(e)}"
            logger.error(error_msg)
            raise ElementNotFoundException(error_msg) from e
    
    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            element = WaitHelper.wait_for_element_visibility(self.driver, locator)
            return element.is_displayed()
        except Exception:
            logger.warning(f"Element not visible or timed out: {locator}")
            return False
    
    def navigate_to_url(self, url):
        """Navigate to a URL"""
        try:
            if not url:
                raise NavigationException("URL cannot be empty")
            self.driver.get(url)
            logger.info(f"Navigated to URL: {url}")
        except Exception as e:
            error_msg = f"Failed to navigate to URL {url}: {str(e)}"
            logger.error(error_msg)
            raise NavigationException(error_msg) from e
    
    def get_current_url(self):
        """Get current URL"""
        try:
            url = self.driver.current_url
            logger.info(f"Current URL: {url}")
            return url
        except Exception as e:
            error_msg = f"Failed to get current URL: {str(e)}"
            logger.error(error_msg)
            raise NavigationException(error_msg) from e
    
    def get_page_title(self):
        """Get page title"""
        try:
            title = self.driver.title
            logger.info(f"Page title: {title}")
            return title
        except Exception as e:
            error_msg = f"Failed to get page title: {str(e)}"
            logger.error(error_msg)
            raise NavigationException(error_msg) from e
