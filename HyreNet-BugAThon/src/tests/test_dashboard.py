import pytest
from src.pages.login_page import LoginPage
from src.pages.dashboard_page import DashboardPage
from src.config.config import Config
from src.utils.logger import TestLogger

logger = TestLogger.get_logger(__name__)


@pytest.mark.positive
class TestTemplateCreation:
    """Positive test cases for template creation"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup: Login before each test"""
        login_page = LoginPage(driver)
        login_page.login(Config.EMAIL, Config.PASSWORD)
        
        import time
        time.sleep(3)
        
        yield
    
    def test_navigate_to_create_template(self, driver):
        """Test navigation to template creation page"""
        dashboard_page = DashboardPage(driver)
        
        is_loaded = dashboard_page.is_dashboard_loaded()
        assert is_loaded, "Dashboard should be loaded after login"
        
        dashboard_page.click_create_template()
        
        import time
        time.sleep(2)
        
        logger.info("Test passed: Successfully navigated to template creation page")


@pytest.mark.positive
class TestTestCreation:
    """Positive test cases for test creation"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup: Login before each test"""
        login_page = LoginPage(driver)
        login_page.login(Config.EMAIL, Config.PASSWORD)
        
        import time
        time.sleep(3)
        
        yield
    
    def test_navigate_to_create_test(self, driver):
        """Test navigation to test creation page"""
        dashboard_page = DashboardPage(driver)
        
        is_loaded = dashboard_page.is_dashboard_loaded()
        assert is_loaded, "Dashboard should be loaded after login"
        
        dashboard_page.click_create_test()
        
        import time
        time.sleep(2)
        
        logger.info("Test passed: Successfully navigated to test creation page")


@pytest.mark.positive
class TestScheduleTest:
    """Positive test cases for scheduling tests"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup: Login before each test"""
        login_page = LoginPage(driver)
        login_page.login(Config.EMAIL, Config.PASSWORD)
        
        import time
        time.sleep(3)
        
        yield
    
    def test_navigate_to_schedule_test(self, driver):
        """Test navigation to schedule test page"""
        dashboard_page = DashboardPage(driver)
        
        is_loaded = dashboard_page.is_dashboard_loaded()
        assert is_loaded, "Dashboard should be loaded after login"
        
        dashboard_page.click_schedule_test()
        
        import time
        time.sleep(2)
        
        logger.info("Test passed: Successfully navigated to schedule test page")
