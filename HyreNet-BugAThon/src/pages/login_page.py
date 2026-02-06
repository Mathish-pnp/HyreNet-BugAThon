from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from src.config.config import Config
from src.utils.logger import TestLogger
from src.utils.exceptions import LoginException, ElementNotFoundException

logger = TestLogger.get_logger(__name__)


class LoginPage(BasePage):
    """Login page object model"""
    
    # Locators
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Login') or contains(text(), 'Sign In')]")
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error') or contains(@class, 'alert-danger')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Forgot Password')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def navigate_to_login(self):
        """Navigate to login page"""
        logger.info("Navigating to login page")
        self.navigate_to_url(Config.BASE_URL)
    
    def enter_email(self, email):
        """Enter email address"""
        logger.info(f"Entering email: {email}")
        self.send_keys(self.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Enter password"""
        logger.info("Entering password")
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        """Click login button"""
        logger.info("Clicking login button")
        self.click_element(self.LOGIN_BUTTON)
    
    def login(self, email=Config.EMAIL, password=Config.PASSWORD):
        """Complete login flow"""
        try:
            if not email or not password:
                raise LoginException("Email and password cannot be empty")
            
            logger.info("Starting login flow")
            self.navigate_to_login()
            self.enter_email(email)
            self.enter_password(password)
            self.click_login_button()
            logger.info("Login flow completed successfully")
        except ElementNotFoundException as e:
            raise LoginException(f"Login element not found: {str(e)}") from e
        except Exception as e:
            error_msg = f"Login failed: {str(e)}"
            logger.error(error_msg)
            raise LoginException(error_msg) from e
    
    def is_error_message_visible(self):
        """Check if error message is visible"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self):
        """Get error message text"""
        if self.is_error_message_visible():
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def click_forgot_password(self):
        """Click forgot password link"""
        logger.info("Clicking forgot password link")
        self.click_element(self.FORGOT_PASSWORD_LINK)
