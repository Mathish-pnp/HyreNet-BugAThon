"""
Test data file for login functionality
"""

valid_credentials = {
    "email": "hyrenet+bugathon@guvi.in",
    "password": "hyrenettest@123"
}

invalid_email_formats = [
    "invalidemail",
    "test@",
    "@test.com",
    "test @example.com",
    "test@.com"
]

sql_injection_payloads = [
    "' OR '1'='1",
    "admin' --",
    "' OR 1=1 --",
    "'; DROP TABLE users; --",
    "' UNION SELECT * FROM users --"
]

special_characters = [
    "Test@#$",
    "Assessment!@#%",
    "Template&*()",
    "Question<>{}",
    "Test|\\/"
]

assessment_data = {
    "title": "Sample Assessment",
    "description": "This is a sample assessment for testing",
    "questions": [
        {
            "type": "MCQ",
            "text": "What is the capital of France?",
            "options": ["Paris", "London", "Berlin", "Madrid"]
        },
        {
            "type": "Short Answer",
            "text": "What is 2+2?"
        }
    ]
}
