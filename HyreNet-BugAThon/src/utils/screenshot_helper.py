import os
from datetime import datetime
from src.config.config import Config
from src.utils.logger import TestLogger
from src.utils.exceptions import HyreNetTestException

logger = TestLogger.get_logger(__name__)


class ScreenshotHelper:
    """Helper class for taking screenshots"""
    
    @staticmethod
    def take_screenshot(driver, test_name):
        """Take and save a screenshot"""
        
        try:
            if not driver:
                raise HyreNetTestException("WebDriver instance is None")
            
            if not os.path.exists(Config.SCREENSHOT_PATH):
                os.makedirs(Config.SCREENSHOT_PATH)
                logger.info(f"Created screenshot directory: {Config.SCREENSHOT_PATH}")
            
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{test_name}_{timestamp}.png"
            screenshot_path = os.path.join(Config.SCREENSHOT_PATH, screenshot_name)
            
            driver.save_screenshot(screenshot_path)
            logger.info(f"Screenshot saved: {screenshot_path}")
            return screenshot_path
        except AttributeError as e:
            logger.error(f"Invalid driver object: {str(e)}")
            raise HyreNetTestException(f"Invalid driver object: {str(e)}") from e
        except IOError as e:
            logger.error(f"Failed to save screenshot (I/O error): {str(e)}")
            raise HyreNetTestException(f"Failed to save screenshot: {str(e)}") from e
        except Exception as e:
            logger.error(f"Failed to take screenshot: {str(e)}")
            raise HyreNetTestException(f"Failed to take screenshot: {str(e)}") from e
