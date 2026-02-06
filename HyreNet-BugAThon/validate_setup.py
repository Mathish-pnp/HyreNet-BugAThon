#!/usr/bin/env python
"""
Validation script to check HyreNet BugAThon project setup
"""

import sys
import os
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.logger import TestLogger
from src.utils.exceptions import *
from src.config.config import Config

logger = TestLogger.get_logger(__name__)


def check_python_version():
    """Check Python version"""
    logger.info("Checking Python version...")
    version = sys.version_info
    logger.info(f"Python version: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        logger.error("Python 3.8+ required")
        return False
    logger.info("✓ Python version OK")
    return True


def check_dependencies():
    """Check if required packages are installed"""
    logger.info("\nChecking dependencies...")
    
    dependencies = {
        'selenium': 'Selenium WebDriver',
        'pytest': 'PyTest Framework',
        'dotenv': 'Python-dotenv',
        'openpyxl': 'OpenPyXL Excel'
    }
    
    all_good = True
    for package, name in dependencies.items():
        try:
            __import__(package)
            logger.info(f"✓ {name} installed")
        except ImportError:
            logger.error(f"✗ {name} NOT installed")
            all_good = False
    
    return all_good


def check_directory_structure():
    """Check if required directories exist"""
    logger.info("\nChecking directory structure...")
    
    required_dirs = [
        'src',
        'src/config',
        'src/pages',
        'src/tests',
        'src/utils',
        'docs',
        'test_data',
        'reports',
        'screenshots',
        'logs',
        '.github'
    ]
    
    all_good = True
    for directory in required_dirs:
        dir_path = PROJECT_ROOT / directory
        if dir_path.exists():
            logger.info(f"✓ {directory}/ exists")
        else:
            logger.error(f"✗ {directory}/ NOT found")
            all_good = False
    
    return all_good


def check_config_files():
    """Check if required config files exist"""
    logger.info("\nChecking configuration files...")
    
    required_files = {
        'src/config/config.py': 'Configuration file',
        'pytest.ini': 'Pytest configuration',
        'conftest.py': 'Pytest fixtures',
        'requirements.txt': 'Dependencies',
        '.env.example': 'Environment example',
        'README.md': 'Documentation'
    }
    
    all_good = True
    for file_path, description in required_files.items():
        full_path = PROJECT_ROOT / file_path
        if full_path.exists():
            logger.info(f"✓ {description} ({file_path})")
        else:
            logger.error(f"✗ {description} ({file_path}) NOT found")
            all_good = False
    
    return all_good


def check_test_files():
    """Check if test files exist"""
    logger.info("\nChecking test files...")
    
    test_files = [
        'src/tests/test_login.py',
        'src/tests/test_assessment.py',
        'src/tests/test_dashboard.py'
    ]
    
    all_good = True
    for test_file in test_files:
        full_path = PROJECT_ROOT / test_file
        if full_path.exists():
            logger.info(f"✓ {test_file}")
        else:
            logger.error(f"✗ {test_file} NOT found")
            all_good = False
    
    return all_good


def check_exception_classes():
    """Check if custom exception classes are properly defined"""
    logger.info("\nChecking custom exception classes...")
    
    try:
        exceptions = [
            HyreNetTestException,
            WebDriverException,
            ElementNotFoundException,
            TimeoutException,
            NavigationException,
            LoginException,
            AssessmentException,
            ValidationException,
            ConfigurationException
        ]
        
        for exc_class in exceptions:
            logger.info(f"✓ {exc_class.__name__} defined")
        
        logger.info("✓ All exception classes properly defined")
        return True
    except Exception as e:
        logger.error(f"✗ Error checking exception classes: {str(e)}")
        return False


def check_config_loading():
    """Check if configuration loads properly"""
    logger.info("\nChecking configuration loading...")
    
    try:
        logger.info(f"Base URL: {Config.BASE_URL}")
        logger.info(f"Browser: {Config.BROWSER}")
        logger.info(f"Headless: {Config.HEADLESS}")
        logger.info(f"Explicit Wait: {Config.EXPLICIT_WAIT}")
        logger.info("✓ Configuration loaded successfully")
        return True
    except Exception as e:
        logger.error(f"✗ Error loading configuration: {str(e)}")
        return False


def create_summary(results):
    """Create validation summary"""
    logger.info("\n" + "="*60)
    logger.info("VALIDATION SUMMARY")
    logger.info("="*60)
    
    checks = [
        ("Python Version", results[0]),
        ("Dependencies", results[1]),
        ("Directory Structure", results[2]),
        ("Configuration Files", results[3]),
        ("Test Files", results[4]),
        ("Exception Classes", results[5]),
        ("Config Loading", results[6])
    ]
    
    passed = sum(1 for _, result in checks if result)
    total = len(checks)
    
    for check_name, result in checks:
        status = "✓ PASS" if result else "✗ FAIL"
        logger.info(f"{check_name}: {status}")
    
    logger.info("="*60)
    logger.info(f"Total: {passed}/{total} checks passed")
    
    if passed == total:
        logger.info("✓ Project setup is complete and ready for testing!")
        return True
    else:
        logger.error("✗ Please fix the failures above before running tests")
        return False


def main():
    """Run all validation checks"""
    logger.info("HyreNet BugAThon - Project Validation")
    logger.info("="*60)
    
    results = [
        check_python_version(),
        check_dependencies(),
        check_directory_structure(),
        check_config_files(),
        check_test_files(),
        check_exception_classes(),
        check_config_loading()
    ]
    
    success = create_summary(results)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
