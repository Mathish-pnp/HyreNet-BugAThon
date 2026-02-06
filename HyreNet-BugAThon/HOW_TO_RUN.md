# HyreNet BugAThon - How to Run Tests

## Quick Start (5 minutes)

### 1. Ensure Virtual Environment is Active
```powershell
# Activate venv (Windows)
.\venv\Scripts\activate

# Or direct path
C:\Users\user\Desktop\hnb\.venv\Scripts\activate
```

### 2. Run All Tests
```powershell
cd c:\Users\user\Desktop\hnb\HyreNet-BugAThon

# Simple run
python run_tests.py

# With HTML report
python run_tests.py --html

# Quiet mode (less verbose)
python run_tests.py -q
```

### 3. Check Results
- **HTML Report**: `reports/test_report.html`
- **Log Files**: `logs/test_*.log`
- **Screenshots**: `screenshots/` (on failures)

---

## Running Different Test Types

### Run Only Positive Tests
```powershell
python run_tests.py --type positive
```

### Run Only Negative Tests
```powershell
python run_tests.py --type negative
```

### Run Only Login Tests
```powershell
python run_tests.py --type login
```

### Run Only Assessment Tests
```powershell
python run_tests.py --type assessment
```

### Run Only Dashboard/Template Tests
```powershell
python run_tests.py --type dashboard
```

---

## Running Specific Test Cases

### Run Specific Test File
```powershell
python run_tests.py --specific src/tests/test_login.py
```

### Run Specific Test Class
```powershell
python run_tests.py --specific src/tests/test_login.py::TestLoginPositive
```

### Run Specific Test Method
```powershell
python run_tests.py --specific src/tests/test_login.py::TestLoginPositive::test_login_page_loads_successfully
```

### Direct Pytest Command
```powershell
# Run a specific test
python -m pytest src/tests/test_login.py::TestLoginPositive::test_login_page_loads_successfully -v

# Run with html report
python -m pytest src/tests/test_login.py -v --html=reports/test_report.html --self-contained-html

# Run with markers
python -m pytest -m positive -v
python -m pytest -m negative -v
```

---

## Advanced Options

### Run Tests in Parallel (requires pytest-xdist)
```powershell
# Install first
pip install pytest-xdist

# Run parallel
python run_tests.py --parallel
```

### Run with Coverage Report (requires pytest-cov)
```powershell
# Install first
pip install pytest-cov

# Run with coverage
python run_tests.py --coverage
```

### Skip HTML Report
```powershell
python run_tests.py --no-report
```

### Verbose Output
```powershell
python run_tests.py                    # Default verbose
python run_tests.py -q                 # Quiet mode
python run_tests.py --type login -q    # Quiet login tests
```

---

## Full Test Runner Options

```powershell
python run_tests.py --help

# Output:
# usage: run_tests.py [-h] [--type {all,positive,negative,login,assessment,dashboard}]
#                     [--specific SPECIFIC] [--parallel] [--coverage]
#                     [--no-report] [-q]
#
# HyreNet BugAThon Test Runner
#
# optional arguments:
#   -h, --help            show this help message and exit
#   --type {all,positive,negative,login,assessment,dashboard}
#                         Type of tests to run (default: all)
#   --specific SPECIFIC   Run specific test file or test case
#   --parallel            Run tests in parallel
#   --coverage            Run tests with coverage report
#   --no-report           Skip HTML report generation
#   -q, --quiet           Quiet mode (less verbose output)
```

---

## Example Commands

### Run All Tests with Report
```powershell
python run_tests.py                         # All tests with HTML report
python run_tests.py --type all              # Explicit all tests
```

### Run Positive Tests Only
```powershell
python run_tests.py --type positive         # All positive tests
python run_tests.py --type login --type positive  # ERROR: Just use -m marker
python -m pytest -m positive -v             # Positive tests directly
```

### Quick Test (Login Only, Quiet)
```powershell
python run_tests.py --type login -q
```

### Continuous Integration (No Report, Verbose)
```powershell
python run_tests.py --no-report -v
```

### Full Test Suite with Coverage
```powershell
python run_tests.py --type all --coverage
```

### Parallel Execution (Fast)
```powershell
python run_tests.py --parallel --type all
```

### Debug Single Test
```powershell
python -m pytest src/tests/test_login.py::TestLoginPositive::test_login_page_loads_successfully -v -s
# -s flag shows print statements (useful for debugging)
```

---

## Understanding Test Output

### HTML Report
After running tests, open:
```
c:\Users\user\Desktop\hnb\HyreNet-BugAThon\reports\test_report.html
```

Shows:
- Pass/Fail status
- Duration
- Error messages
- Stack traces
- Test details

### Log Files
```
c:\Users\user\Desktop\hnb\HyreNet-BugAThon\logs\test_YYYY-MM-DD_HH-MM-SS.log
```

Contains:
- Detailed execution logs
- All operations performed
- Errors with context
- Timestamps

### Screenshots
```
c:\Users\user\Desktop\hnb\HyreNet-BugAThon\screenshots\
```

Captured on test failures:
- `test_name_FAILED_YYYY-MM-DD_HH-MM-SS.png`

---

## Troubleshooting

### Tests Not Running
```powershell
# Validate setup
python validate_setup.py

# Check if all 17 tests collected
python -m pytest src/tests/ --collect-only -q
```

### WebDriver Not Found
```powershell
# Selenium will auto-download drivers
# If issue persists, clear cache:
pip cache purge
pip install -r requirements.txt --force-reinstall
```

### Timeout Issues
Edit `src/config/config.py`:
```python
EXPLICIT_WAIT = 20  # Increase from default 15
```

### Unicode Encoding Issues
Run with UTF-8 encoding:
```powershell
$env:PYTHONIOENCODING = "utf-8"
python run_tests.py
```

---

## Complete Workflow Example

### Step 1: Navigate to Project
```powershell
cd c:\Users\user\Desktop\hnb\HyreNet-BugAThon
```

### Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\activate
```

### Step 3: Run Tests
```powershell
# Option A: All tests
python run_tests.py

# Option B: Specific type
python run_tests.py --type login

# Option C: Specific test case
python run_tests.py --specific src/tests/test_login.py::TestLoginPositive
```

### Step 4: Check Results
```powershell
# Open HTML report (Windows)
start reports/test_report.html

# Or check logs
cat logs/test_*.log | tail -50
```

---

## Test Configuration

### Headless Mode (No Browser Window)
Edit `.env`:
```
HEADLESS=true
```

Or set directly:
```powershell
$env:HEADLESS = "true"
python run_tests.py
```

### Change Browser
Edit `.env`:
```
BROWSER=firefox      # chrome, firefox, edge
```

Or:
```powershell
$env:BROWSER = "firefox"
python run_tests.py
```

### Parallel Execution
Edit `src/config/config.py`:
```python
PARALLEL_EXECUTION = True
```

---

## Adding Your Manual Test Findings

After running automated tests:

1. **Document Bugs**
   - Open `docs/BUG_REPORT.xlsx`
   - Add bugs you found during manual testing
   - Fill: ID, Title, Severity, Description, Steps, Screenshots

2. **Update RTM**
   - Open `docs/RTM.xlsx`
   - Link test cases to requirements
   - Mark coverage status

3. **Add Test Cases**
   - If you find new scenarios, add to `docs/TEST_CASES.xlsx`
   - Update test files if needed

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `python run_tests.py` | Run all tests with HTML report |
| `python run_tests.py --type login` | Run only login tests |
| `python run_tests.py --type positive` | Run only positive tests |
| `python run_tests.py --specific src/tests/test_login.py` | Run specific file |
| `python run_tests.py --parallel` | Run tests in parallel |
| `python run_tests.py --coverage` | Generate coverage report |
| `python validate_setup.py` | Validate project setup |
| `python -m pytest src/tests/ --collect-only -q` | List all tests |

---

## Next Steps

1. ✅ Validate setup: `python validate_setup.py`
2. ✅ Run tests: `python run_tests.py --type login -q`
3. ✅ Check report: Open `reports/test_report.html`
4. ✅ Document bugs: Fill `docs/BUG_REPORT.xlsx`
5. ✅ Push to GitHub: `git push origin main`

---

**Last Updated**: February 6, 2026
