"""
Custom exception classes for HyreNet test automation
"""


class HyreNetTestException(Exception):
    """Base exception class for HyreNet testing"""
    pass


class WebDriverException(HyreNetTestException):
    """Exception raised when WebDriver creation or management fails"""
    pass


class ElementNotFoundException(HyreNetTestException):
    """Exception raised when an element is not found"""
    pass


class TimeoutException(HyreNetTestException):
    """Exception raised when element wait times out"""
    pass


class NavigationException(HyreNetTestException):
    """Exception raised when navigation fails"""
    pass


class LoginException(HyreNetTestException):
    """Exception raised when login operation fails"""
    pass


class AssessmentException(HyreNetTestException):
    """Exception raised when assessment operation fails"""
    pass


class ValidationException(HyreNetTestException):
    """Exception raised when validation fails"""
    pass


class ConfigurationException(HyreNetTestException):
    """Exception raised when configuration is invalid"""
    pass
