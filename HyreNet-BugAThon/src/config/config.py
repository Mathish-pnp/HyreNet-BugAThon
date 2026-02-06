import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration for HyreNet Testing"""
    
    # Application URLs
    BASE_URL = "https://app.hyrenet.in/"
    
    # Login Credentials
    EMAIL = os.getenv("EMAIL", "hyrenet+bugathon@guvi.in")
    PASSWORD = os.getenv("PASSWORD", "hyrenettest@123")
    
    # Browser Configuration
    BROWSER = os.getenv("BROWSER", "chrome").lower()
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 15
    
    # Screenshot Configuration
    SCREENSHOT_PATH = "screenshots/"
    REPORT_PATH = "reports/"
    
    # Test Data
    TEST_DATA_PATH = "test_data/"
    
    # Parallel Execution
    PARALLEL_EXECUTION = os.getenv("PARALLEL_EXECUTION", "false").lower() == "true"
    
    # Browser Window Size
    WINDOW_WIDTH = 1920
    WINDOW_HEIGHT = 1080


class TestConfig(Config):
    """Test-specific configuration"""
    TESTING = True
