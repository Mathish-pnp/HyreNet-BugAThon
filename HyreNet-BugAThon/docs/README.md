# Excel Templates for HyreNet BugAThon

This directory contains Excel templates for bug reporting and documentation.

## Files:
- `BUG_REPORT.xlsx` - Bug report template
- `RTM.xlsx` - Requirement Traceability Matrix
- `TEST_CASES.xlsx` - Test case documentation

### How to Use:

1. **Bug Report Template**
   - Create a new entry for each bug found
   - Fill in: Bug ID, Title, Severity, Description, Steps to Reproduce, Expected/Actual Results
   - Attach screenshots as evidence

2. **RTM Template**
   - Link requirements to test cases
   - Track coverage and status
   - Update as you complete testing

3. **Test Cases**
   - Document all test cases
   - Include test data
   - Mark execution status

Excel files should be created using openpyxl. You can create and populate them programmatically using:

```python
from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws['A1'] = 'Bug ID'
ws['B1'] = 'Title'
# ... add more columns
wb.save('BUG_REPORT.xlsx')
```
