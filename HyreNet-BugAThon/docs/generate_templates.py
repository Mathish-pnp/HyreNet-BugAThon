"""
Script to create Excel templates for HyreNet BugAThon
Run this script to generate the required Excel files
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
import os

def create_bug_report_template():
    """Create bug report Excel template"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Bug Reports"
    
    # Define headers
    headers = [
        "Bug ID",
        "Title",
        "Component",
        "Severity",
        "Status",
        "Description",
        "Steps to Reproduce",
        "Expected Result",
        "Actual Result",
        "Date Reported",
        "Reporter",
        "Priority",
        "Attachments"
    ]
    
    # Add headers
    ws.append(headers)
    
    # Format header row
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    # Set column widths
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 12
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 30
    ws.column_dimensions['G'].width = 35
    ws.column_dimensions['H'].width = 25
    ws.column_dimensions['I'].width = 25
    ws.column_dimensions['J'].width = 15
    ws.column_dimensions['K'].width = 15
    ws.column_dimensions['L'].width = 12
    ws.column_dimensions['M'].width = 20
    
    # Set row height
    ws.row_dimensions[1].height = 30
    
    # Save workbook
    docs_path = os.path.dirname(__file__)
    wb.save(os.path.join(docs_path, 'BUG_REPORT.xlsx'))
    print("✓ BUG_REPORT.xlsx created successfully")


def create_rtm_template():
    """Create RTM (Requirement Traceability Matrix) Excel template"""
    wb = Workbook()
    ws = wb.active
    ws.title = "RTM"
    
    # Define headers
    headers = [
        "Requirement ID",
        "Requirement Description",
        "Test Case ID",
        "Test Case Name",
        "Status",
        "Priority",
        "Coverage %",
        "Date Tested",
        "Approved By"
    ]
    
    # Add headers
    ws.append(headers)
    
    # Format header row
    header_fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    # Set column widths
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 30
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 25
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 12
    ws.column_dimensions['G'].width = 12
    ws.column_dimensions['H'].width = 15
    ws.column_dimensions['I'].width = 15
    
    # Set row height
    ws.row_dimensions[1].height = 30
    
    # Save workbook
    docs_path = os.path.dirname(__file__)
    wb.save(os.path.join(docs_path, 'RTM.xlsx'))
    print("✓ RTM.xlsx created successfully")


def create_test_cases_template():
    """Create test cases Excel template"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Cases"
    
    # Define headers
    headers = [
        "Test Case ID",
        "Test Case Name",
        "Module",
        "Preconditions",
        "Test Steps",
        "Expected Result",
        "Actual Result",
        "Status",
        "Severity",
        "Date Executed",
        "Executed By",
        "Remarks"
    ]
    
    # Add headers
    ws.append(headers)
    
    # Format header row
    header_fill = PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=11)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    
    # Set column widths
    ws.column_dimensions['A'].width = 15
    ws.column_dimensions['B'].width = 25
    ws.column_dimensions['C'].width = 15
    ws.column_dimensions['D'].width = 25
    ws.column_dimensions['E'].width = 30
    ws.column_dimensions['F'].width = 25
    ws.column_dimensions['G'].width = 25
    ws.column_dimensions['H'].width = 12
    ws.column_dimensions['I'].width = 12
    ws.column_dimensions['J'].width = 15
    ws.column_dimensions['K'].width = 15
    ws.column_dimensions['L'].width = 20
    
    # Set row height
    ws.row_dimensions[1].height = 30
    
    # Save workbook
    docs_path = os.path.dirname(__file__)
    wb.save(os.path.join(docs_path, 'TEST_CASES.xlsx'))
    print("✓ TEST_CASES.xlsx created successfully")


if __name__ == "__main__":
    print("Creating Excel templates for HyreNet BugAThon...\n")
    try:
        create_bug_report_template()
        create_rtm_template()
        create_test_cases_template()
        print("\n✓ All templates created successfully!")
        print("\nPlease fill in the templates with your findings.")
    except Exception as e:
        print(f"✗ Error creating templates: {str(e)}")
