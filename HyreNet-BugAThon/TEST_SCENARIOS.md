# HyreNet BugAThon Automation Project

Environment Configuration for credentials. Create a `.env` file in the root directory:

```
EMAIL=hyrenet+bugathon@guvi.in
PASSWORD=hyrenettest@123
BROWSER=chrome
HEADLESS=false
```

## Test Scenarios

### Login Functionality
1. **TS001**: Valid Credentials Login
   - Positive test to verify login with correct email and password
   - Expected: User is redirected to dashboard

2. **TS002**: Invalid Email Format
   - Negative test to verify email validation
   - Expected: Error message displayed or login fails

3. **TS003**: Empty Email Field
   - Negative test for empty email field
   - Expected: Validation error shown

4. **TS004**: Empty Password Field
   - Negative test for empty password field
   - Expected: Validation error shown

5. **TS005**: Incorrect Credentials
   - Negative test with wrong password
   - Expected: Error message displayed

6. **TS006**: SQL Injection Attempt
   - Security test using SQL injection payload
   - Expected: Handled safely without database exposure

### Assessment Creation
1. **TS007**: Create Assessment (Positive)
   - Create assessment with title and description
   - Expected: Assessment created successfully

2. **TS008**: Create Assessment Without Title (Negative)
   - Attempt to create assessment without title
   - Expected: Validation error or save fails

3. **TS009**: Multiple Questions Addition
   - Add multiple questions to assessment
   - Expected: All questions saved correctly

4. **TS010**: Special Characters in Title
   - Test special characters handling in assessment title
   - Expected: Handled appropriately

### Template Creation
1. **TS011**: Navigate to Template Creation
   - Access template creation page
   - Expected: Page loaded successfully

### Test Management
1. **TS012**: Create Test
   - Create a new test from templates
   - Expected: Test created successfully

2. **TS013**: Schedule Test
   - Schedule test for candidates
   - Expected: Test scheduled with correct parameters

3. **TS014**: Test Delivery
   - Deliver test to candidates
   - Expected: Test accessible to candidates

## Requirement Traceability Matrix (RTM)

| Req ID | Requirement | Test Case | Status |
|--------|-------------|-----------|--------|
| REQ001 | Users must login with valid credentials | TS001 | Active |
| REQ002 | Email validation must be enforced | TS002 | Active |
| REQ003 | Password field is mandatory | TS004 | Active |
| REQ004 | Invalid credentials show error | TS005 | Active |
| REQ005 | SQL injection should be prevented | TS006 | Active |
| REQ006 | Assessment title is mandatory | TS008 | Active |
| REQ007 | Multiple questions can be added | TS009 | Active |
| REQ008 | Template creation available | TS011 | Active |
| REQ009 | Test creation functionality | TS012 | Active |
| REQ010 | Test scheduling feature | TS013 | Active |

## Bug Report Template

See `Bug_Report_Template.xlsx` for detailed bug reporting format including:
- Bug ID
- Title
- Severity (Critical, High, Medium, Low)
- Status (Open, In Progress, Fixed, Closed)
- Description
- Steps to Reproduce
- Expected Result
- Actual Result
- Attachments (Screenshots/Videos)
- Reporter
- Date Reported
- Priority
- Component/Module
