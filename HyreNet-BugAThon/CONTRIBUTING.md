# Contributing to HyreNet BugAThon

Thank you for participating in the HyreNet BugAThon challenge!

## Code of Conduct
- Maintain confidentiality - do not share the problem statement
- Do not use company name in code or documentation
- Focus on bug identification and quality testing
- Respect intellectual property rights

## Bug Reporting Guidelines

### When Reporting a Bug

1. **Test thoroughly** before reporting
2. **Provide clear steps** to reproduce
3. **Include screenshots** or videos when possible
4. **Document actual vs. expected** results
5. **Assign appropriate severity** level

### Bug Severity Levels
- **Critical**: Security risk, app crash, data loss
- **High**: Major feature broken
- **Medium**: Minor feature issue
- **Low**: Cosmetic or documentation issue

## Test Case Development

### Best Practices
- Write clear, focused test cases
- Follow POM (Page Object Model) pattern
- Use meaningful names and comments
- Test both positive and negative scenarios
- Maintain 80%+ code coverage

### Test Structure
```python
@pytest.mark.positive
class TestFeatureName:
    def test_descriptive_name(self, driver):
        # Arrange
        # Act
        # Assert
```

## Submitting Your Work

1. Push to GitHub with proper commit messages
2. Complete README.md with project details
3. Submit bug report in Excel format
4. Include RTM (Requirement Traceability Matrix)
5. Provide screenshots and video links
6. No credential storage in code

## Question Guidelines

- Use descriptive test method names
- Keep methods focused on single responsibility
- Document edge cases
- Clean up after test execution

## Review Process

All submissions will be evaluated on:
- Number and quality of bugs identified
- Code quality and maintainability
- Test coverage and scenarios
- Documentation completeness
- Adherence to framework standards

---

**Remember**: The goal is quality bug detection, not just code coverage!
