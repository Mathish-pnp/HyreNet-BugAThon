from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from src.config.config import Config
from src.utils.exceptions import WebDriverException
from src.utils.logger import TestLogger

logger = TestLogger.get_logger(__name__)


class DriverFactory:
    """Factory class for creating WebDriver instances"""
    
    @staticmethod
    def create_driver():
        """Create and return a WebDriver instance based on configuration"""
        
        try:
            if Config.BROWSER == "chrome":
                return DriverFactory._create_chrome_driver()
            elif Config.BROWSER == "firefox":
                return DriverFactory._create_firefox_driver()
            elif Config.BROWSER == "edge":
                return DriverFactory._create_edge_driver()
            else:
                error_msg = f"Unsupported browser: {Config.BROWSER}. Supported: chrome, firefox, edge"
                logger.error(error_msg)
                raise WebDriverException(error_msg)
        except WebDriverException as e:
            logger.error(f"Browser configuration error: {str(e)}")
            raise
        except Exception as e:
            error_msg = f"Failed to create WebDriver: {str(e)}"
            logger.error(error_msg)
            raise WebDriverException(error_msg) from e
    
    @staticmethod
    def _create_chrome_driver():
        """Create Chrome WebDriver"""
        try:
            options = ChromeOptions()
            
            if Config.HEADLESS:
                options.add_argument("--headless")
            
            options.add_argument(f"--window-size={Config.WINDOW_WIDTH},{Config.WINDOW_HEIGHT}")
            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--start-maximized")
            prefs = {"profile.default_content_setting_values.notifications": 2}
            options.add_experimental_option("prefs", prefs)
            
            driver = webdriver.Chrome(options=options)
            logger.info(f"Chrome WebDriver created successfully")
            return driver
        except Exception as e:
            error_msg = f"Failed to create Chrome WebDriver: {str(e)}"
            logger.error(error_msg)
            raise WebDriverException(error_msg) from e
    
    @staticmethod
    def _create_firefox_driver():
        """Create Firefox WebDriver"""
        try:
            options = FirefoxOptions()
            
            if Config.HEADLESS:
                options.add_argument("--headless")
            
            options.add_argument(f"--width={Config.WINDOW_WIDTH}")
            options.add_argument(f"--height={Config.WINDOW_HEIGHT}")
            
            driver = webdriver.Firefox(options=options)
            logger.info(f"Firefox WebDriver created successfully")
            return driver
        except Exception as e:
            error_msg = f"Failed to create Firefox WebDriver: {str(e)}"
            logger.error(error_msg)
            raise WebDriverException(error_msg) from e
    
    @staticmethod
    def _create_edge_driver():
        """Create Edge WebDriver"""
        try:
            from selenium.webdriver.edge.options import Options as EdgeOptions
            
            options = EdgeOptions()
            
            if Config.HEADLESS:
                options.add_argument("--headless")
            
            options.add_argument(f"--window-size={Config.WINDOW_WIDTH},{Config.WINDOW_HEIGHT}")
            
            driver = webdriver.Edge(options=options)
            logger.info(f"Edge WebDriver created successfully")
            return driver
        except Exception as e:
            error_msg = f"Failed to create Edge WebDriver: {str(e)}"
            logger.error(error_msg)
            raise WebDriverException(error_msg) from e
