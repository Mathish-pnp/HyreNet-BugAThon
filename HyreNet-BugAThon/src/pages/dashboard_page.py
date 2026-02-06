from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from src.utils.logger import TestLogger

logger = TestLogger.get_logger(__name__)


class DashboardPage(BasePage):
    """Dashboard page object model"""
    
    # Locators
    DASHBOARD_TITLE = (By.XPATH, "//h1[contains(text(), 'Dashboard')]")
    CREATE_ASSESSMENT_BUTTON = (By.XPATH, "//button[contains(text(), 'Create Assessment')]")
    CREATE_TEMPLATE_BUTTON = (By.XPATH, "//button[contains(text(), 'Create Template')]")
    CREATE_TEST_BUTTON = (By.XPATH, "//button[contains(text(), 'Create Test')]")
    SCHEDULE_TEST_BUTTON = (By.XPATH, "//button[contains(text(), 'Schedule Test')]")
    ASSESSMENT_LIST = (By.XPATH, "//div[contains(@class, 'assessment')]")
    USER_PROFILE_ICON = (By.XPATH, "//img[@class='profile-icon']")
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(), 'Logout') or contains(text(), 'Sign Out')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def is_dashboard_loaded(self):
        """Check if dashboard is loaded"""
        logger.info("Checking if dashboard is loaded")
        return self.is_element_visible(self.DASHBOARD_TITLE)
    
    def click_create_assessment(self):
        """Click create assessment button"""
        logger.info("Clicking create assessment button")
        self.click_element(self.CREATE_ASSESSMENT_BUTTON)
    
    def click_create_template(self):
        """Click create template button"""
        logger.info("Clicking create template button")
        self.click_element(self.CREATE_TEMPLATE_BUTTON)
    
    def click_create_test(self):
        """Click create test button"""
        logger.info("Clicking create test button")
        self.click_element(self.CREATE_TEST_BUTTON)
    
    def click_schedule_test(self):
        """Click schedule test button"""
        logger.info("Clicking schedule test button")
        self.click_element(self.SCHEDULE_TEST_BUTTON)
    
    def logout(self):
        """Logout from dashboard"""
        logger.info("Logging out")
        self.click_element(self.USER_PROFILE_ICON)
        self.click_element(self.LOGOUT_BUTTON)
    
    def get_assessment_count(self):
        """Get count of assessments"""
        assessments = self.find_elements(self.ASSESSMENT_LIST)
        return len(assessments)
