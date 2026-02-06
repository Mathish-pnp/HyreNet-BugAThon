# Logs Directory

This directory stores test execution logs and debug information.

## Log Files

Logs are generated automatically during test execution with timestamps:
- `test_YYYY-MM-DD_HH-MM-SS.log` - Execution logs

## Viewing Logs

Access logs during development to:
- Debug test failures
- Understand application behavior
- Track element interactions
- Monitor timing and waits

## Log Format

Logs follow this format:
```
2026-02-06 10:15:30 - test_login - INFO - Navigating to login page
2026-02-06 10:15:31 - test_login - INFO - Entering email: test@example.com
```

## Cleanup

Old logs are kept for reference. Archive or delete periodically to manage disk space.
