from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage
from src.utils.logger import TestLogger
from src.utils.exceptions import AssessmentException, ValidationException

logger = TestLogger.get_logger(__name__)


class AssessmentPage(BasePage):
    """Assessment creation page object model"""
    
    # Locators
    ASSESSMENT_TITLE_INPUT = (By.ID, "assessment-title")
    ASSESSMENT_DESCRIPTION_INPUT = (By.ID, "assessment-description")
    QUESTION_TYPE_DROPDOWN = (By.ID, "question-type")
    QUESTION_TEXT_INPUT = (By.ID, "question-text")
    ADD_QUESTION_BUTTON = (By.XPATH, "//button[contains(text(), 'Add Question')]")
    SAVE_ASSESSMENT_BUTTON = (By.XPATH, "//button[contains(text(), 'Save Assessment')]")
    CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), 'Cancel')]")
    QUESTION_LIST = (By.XPATH, "//div[contains(@class, 'question-item')]")
    DELETE_QUESTION_BUTTON = (By.XPATH, "//button[contains(text(), 'Delete')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
    
    def enter_assessment_title(self, title):
        """Enter assessment title"""
        logger.info(f"Entering assessment title: {title}")
        self.send_keys(self.ASSESSMENT_TITLE_INPUT, title)
    
    def enter_assessment_description(self, description):
        """Enter assessment description"""
        logger.info(f"Entering assessment description: {description}")
        self.send_keys(self.ASSESSMENT_DESCRIPTION_INPUT, description)
    
    def select_question_type(self, question_type):
        """Select question type from dropdown"""
        logger.info(f"Selecting question type: {question_type}")
        dropdown = self.find_element(self.QUESTION_TYPE_DROPDOWN)
        dropdown.send_keys(question_type)
    
    def enter_question_text(self, question_text):
        """Enter question text"""
        logger.info(f"Entering question text: {question_text}")
        self.send_keys(self.QUESTION_TEXT_INPUT, question_text)
    
    def click_add_question(self):
        """Click add question button"""
        logger.info("Clicking add question button")
        self.click_element(self.ADD_QUESTION_BUTTON)
    
    def click_save_assessment(self):
        """Click save assessment button"""
        logger.info("Clicking save assessment button")
        self.click_element(self.SAVE_ASSESSMENT_BUTTON)
    
    def click_cancel(self):
        """Click cancel button"""
        logger.info("Clicking cancel button")
        self.click_element(self.CANCEL_BUTTON)
    
    def get_question_count(self):
        """Get count of added questions"""
        questions = self.find_elements(self.QUESTION_LIST)
        return len(questions)
    
    def create_assessment(self, title, description, questions):
        """Complete assessment creation flow"""
        try:
            if not title:
                raise ValidationException("Assessment title cannot be empty")
            if not questions:
                raise ValidationException("At least one question is required")
            
            logger.info("Starting assessment creation")
            self.enter_assessment_title(title)
            self.enter_assessment_description(description)
            
            for idx, question in enumerate(questions, 1):
                try:
                    question_type = question.get('type', 'MCQ')
                    question_text = question.get('text', '')
                    
                    if not question_text:
                        logger.warning(f"Question {idx} has empty text, skipping")
                        continue
                    
                    self.select_question_type(question_type)
                    self.enter_question_text(question_text)
                    self.click_add_question()
                except Exception as e:
                    logger.error(f"Failed to add question {idx}: {str(e)}")
                    raise AssessmentException(f"Failed to add question {idx}: {str(e)}") from e
            
            self.click_save_assessment()
            logger.info("Assessment created successfully")
        except (AssessmentException, ValidationException):
            raise
        except Exception as e:
            error_msg = f"Assessment creation failed: {str(e)}"
            logger.error(error_msg)
            raise AssessmentException(error_msg) from e
