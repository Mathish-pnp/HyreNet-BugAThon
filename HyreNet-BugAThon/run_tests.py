#!/usr/bin/env python
"""
Test Runner Script for HyreNet BugAThon
Executes tests with error handling and generates reports
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

from src.utils.logger import TestLogger

logger = TestLogger.get_logger(__name__)


def run_tests(test_type="all", verbose=True, html_report=True):
    """
    Run tests based on type
    
    Args:
        test_type: 'all', 'positive', 'negative', 'login', 'assessment', 'dashboard'
        verbose: Print verbose output
        html_report: Generate HTML report
    """
    try:
        logger.info(f"Starting test execution: {test_type}")
        
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "src/tests/"
        ]
        
        if test_type == "positive":
            cmd.extend(["-m", "positive"])
        elif test_type == "negative":
            cmd.extend(["-m", "negative"])
        elif test_type == "login":
            cmd.append("src/tests/test_login.py")
        elif test_type == "assessment":
            cmd.append("src/tests/test_assessment.py")
        elif test_type == "dashboard":
            cmd.append("src/tests/test_dashboard.py")
        
        if verbose:
            cmd.append("-v")
        
        if html_report:
            cmd.extend([
                "--html=reports/test_report.html",
                "--self-contained-html"
            ])
        
        cmd.append("--tb=short")
        
        logger.info(f"Running command: {' '.join(cmd)}")
        result = subprocess.run(cmd, cwd=PROJECT_ROOT)
        
        if result.returncode == 0:
            logger.info("✓ All tests passed successfully")
        else:
            logger.error(f"✗ Tests failed with exit code: {result.returncode}")
        
        return result.returncode
    
    except Exception as e:
        logger.error(f"Error running tests: {str(e)}")
        return 1


def run_specific_test(test_path):
    """Run a specific test file or test case"""
    try:
        logger.info(f"Running specific test: {test_path}")
        
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            test_path,
            "-v",
            "--tb=short"
        ]
        
        result = subprocess.run(cmd, cwd=PROJECT_ROOT)
        return result.returncode
    
    except Exception as e:
        logger.error(f"Error running specific test: {str(e)}")
        return 1


def run_parallel_tests():
    """Run tests in parallel (requires pytest-xdist)"""
    try:
        logger.info("Running tests in parallel")
        
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "src/tests/",
            "-n",
            "auto",
            "-v",
            "--html=reports/test_report.html",
            "--self-contained-html"
        ]
        
        result = subprocess.run(cmd, cwd=PROJECT_ROOT)
        return result.returncode
    
    except Exception as e:
        logger.error(f"Error running parallel tests: {str(e)}")
        return 1


def run_with_coverage():
    """Run tests with coverage report (requires pytest-cov)"""
    try:
        logger.info("Running tests with coverage")
        
        cmd = [
            sys.executable,
            "-m",
            "pytest",
            "src/tests/",
            "--cov=src",
            "--cov-report=html",
            "--cov-report=term",
            "-v"
        ]
        
        result = subprocess.run(cmd, cwd=PROJECT_ROOT)
        return result.returncode
    
    except Exception as e:
        logger.error(f"Error running tests with coverage: {str(e)}")
        return 1


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="HyreNet BugAThon Test Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_tests.py                    # Run all tests
  python run_tests.py --type positive    # Run positive tests only
  python run_tests.py --type negative    # Run negative tests only
  python run_tests.py --type login       # Run login tests
  python run_tests.py --specific test_login.py::TestLoginPositive
  python run_tests.py --parallel         # Run tests in parallel
  python run_tests.py --coverage         # Run with coverage report
        """
    )
    
    parser.add_argument(
        "--type",
        choices=["all", "positive", "negative", "login", "assessment", "dashboard"],
        default="all",
        help="Type of tests to run (default: all)"
    )
    parser.add_argument(
        "--specific",
        help="Run specific test file or test case (e.g., src/tests/test_login.py::TestLoginPositive)"
    )
    parser.add_argument(
        "--parallel",
        action="store_true",
        help="Run tests in parallel"
    )
    parser.add_argument(
        "--coverage",
        action="store_true",
        help="Run tests with coverage report"
    )
    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Skip HTML report generation"
    )
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Quiet mode (less verbose output)"
    )
    
    args = parser.parse_args()
    
    try:
        if args.specific:
            exit_code = run_specific_test(args.specific)
        elif args.parallel:
            exit_code = run_parallel_tests()
        elif args.coverage:
            exit_code = run_with_coverage()
        else:
            exit_code = run_tests(
                test_type=args.type,
                verbose=not args.quiet,
                html_report=not args.no_report
            )
        
        sys.exit(exit_code)
    
    except KeyboardInterrupt:
        logger.warning("Test execution interrupted by user")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
