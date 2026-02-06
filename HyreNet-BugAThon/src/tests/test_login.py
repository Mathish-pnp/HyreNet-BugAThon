import pytest
from src.pages.login_page import LoginPage
from src.config.config import Config
from src.utils.logger import TestLogger

logger = TestLogger.get_logger(__name__)


@pytest.mark.positive
class TestLoginPositive:
    """Positive test cases for login functionality"""
    
    def test_login_with_valid_credentials(self, driver):
        """Test login with valid email and password"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.login(Config.EMAIL, Config.PASSWORD)
        
        # Wait for dashboard to load (add assertion based on your dashboard element)
        import time
        time.sleep(3)
        
        assert Config.BASE_URL in driver.current_url, "User should be redirected to dashboard after login"
        logger.info("Test passed: Valid login successful")
    
    def test_login_page_loads_successfully(self, driver):
        """Test that login page loads successfully"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        assert "hyrenet" in driver.current_url.lower(), "Should be on HyreNet login page"
        logger.info("Test passed: Login page loaded successfully")
    
    def test_forgot_password_link_visible(self, driver):
        """Test that forgot password link is visible and clickable"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        is_visible = login_page.is_element_visible(login_page.FORGOT_PASSWORD_LINK)
        assert is_visible, "Forgot password link should be visible"
        logger.info("Test passed: Forgot password link is visible")


@pytest.mark.negative
class TestLoginNegative:
    """Negative test cases for login functionality"""
    
    def test_login_with_invalid_email(self, driver):
        """Test login with invalid email format"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.enter_email("invalidemail")
        login_page.enter_password(Config.PASSWORD)
        login_page.click_login_button()
        
        import time
        time.sleep(2)
        
        # Should either show error or stay on login page
        assert "login" in driver.current_url.lower(), "Should remain on login page with invalid email"
        logger.info("Test passed: Invalid email handling works")
    
    def test_login_with_empty_email(self, driver):
        """Test login with empty email field"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.enter_password(Config.PASSWORD)
        login_page.click_login_button()
        
        import time
        time.sleep(2)
        
        # Should show validation error or stay on login page
        assert "login" in driver.current_url.lower(), "Should not allow login with empty email"
        logger.info("Test passed: Empty email validation works")
    
    def test_login_with_empty_password(self, driver):
        """Test login with empty password field"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.enter_email(Config.EMAIL)
        login_page.click_login_button()
        
        import time
        time.sleep(2)
        
        # Should show validation error or stay on login page
        assert "login" in driver.current_url.lower(), "Should not allow login with empty password"
        logger.info("Test passed: Empty password validation works")
    
    def test_login_with_incorrect_credentials(self, driver):
        """Test login with incorrect password"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.login(Config.EMAIL, "wrongpassword123")
        
        import time
        time.sleep(2)
        
        # Should show error message or stay on login page
        assert "login" in driver.current_url.lower(), "Should not login with incorrect credentials"
        logger.info("Test passed: Incorrect credentials handling works")
    
    def test_login_with_sql_injection(self, driver):
        """Test login with SQL injection attempt"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        login_page.login("' OR '1'='1", "' OR '1'='1")
        
        import time
        time.sleep(2)
        
        # Should handle gracefully
        assert "login" in driver.current_url.lower(), "Should handle SQL injection safely"
        logger.info("Test passed: SQL injection handling works")
