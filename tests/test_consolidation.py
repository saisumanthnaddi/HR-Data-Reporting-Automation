"""
Unit Tests for HR Data Reporting Automation

Test suite for data consolidation and report generation functionality.
"""

import unittest
import pandas as pd
from pathlib import Path
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.consolidate_data import AttendanceConsolidator
from src.report_generator import ReportGenerator
from src.utils import validate_dataframe_columns, setup_logging


class TestAttendanceConsolidator(unittest.TestCase):
    """Test cases for AttendanceConsolidator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_data = pd.DataFrame({
            'Employee_ID': ['E001', 'E002', 'E003'],
            'Employee_Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
            'Training_Name': ['Safety Training', 'Safety Training', 'Safety Training'],
            'Training_Date': ['2026-03-01', '2026-03-01', '2026-03-01'],
            'Attendance_Status': ['Present', 'Absent', 'Present'],
            'Department': ['IT', 'HR', 'Finance'],
            'Training_Duration': [4, 4, 4]
        })
        
        self.consolidator = AttendanceConsolidator(input_dir='data/raw/')
    
    def test_standardize_columns(self):
        """Test column name standardization."""
        df_with_variants = pd.DataFrame({
            'Employee ID': ['E001'],
            'Name': ['John Doe'],
            'Training': ['Safety'],
            'Status': ['Present']
        })
        
        standardized = self.consolidator.standardize_columns(df_with_variants)
        
        self.assertIn('Employee_ID', standardized.columns)
        self.assertIn('Employee_Name', standardized.columns)
        self.assertIn('Training_Name', standardized.columns)
        self.assertIn('Attendance_Status', standardized.columns)
    
    def test_validate_data(self):
        """Test data validation and cleaning."""
        # Add some messy data
        messy_data = self.sample_data.copy()
        messy_data.loc[0, 'Attendance_Status'] = 'p'  # Should convert to Present
        messy_data.loc[1, 'Attendance_Status'] = 'a'  # Should convert to Absent
        
        cleaned = self.consolidator.validate_data(messy_data)
        
        self.assertEqual(cleaned.loc[0, 'Attendance_Status'], 'Present')
        self.assertEqual(cleaned.loc[1, 'Attendance_Status'], 'Absent')


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.sample_data = pd.DataFrame({
            'Employee_ID': ['E001', 'E002', 'E003', 'E001', 'E002'],
            'Employee_Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'John Doe', 'Jane Smith'],
            'Training_Name': ['Safety', 'Safety', 'Safety', 'Leadership', 'Leadership'],
            'Training_Date': pd.to_datetime(['2026-03-01', '2026-03-01', '2026-03-01', 
                                            '2026-03-05', '2026-03-05']),
            'Attendance_Status': ['Present', 'Absent', 'Present', 'Present', 'Present'],
            'Department': ['IT', 'HR', 'Finance', 'IT', 'HR'],
            'Training_Duration': [4, 4, 4, 8, 8]
        })
        
        self.reporter = ReportGenerator(self.sample_data)
    
    def test_calculate_attendance_summary(self):
        """Test overall attendance summary calculation."""
        summary = self.reporter.calculate_attendance_summary()
        
        self.assertFalse(summary.empty)
        self.assertTrue(any(summary['Metric'] == 'Total Records'))
        self.assertTrue(any(summary['Metric'] == 'Present'))
        self.assertTrue(any(summary['Metric'] == 'Absent'))
    
    def test_calculate_department_summary(self):
        """Test department-wise summary calculation."""
        dept_summary = self.reporter.calculate_department_summary()
        
        self.assertFalse(dept_summary.empty)
        self.assertIn('Department', dept_summary.columns)
        self.assertIn('Attendance_Rate_%', dept_summary.columns)
        self.assertEqual(len(dept_summary), 3)  # IT, HR, Finance
    
    def test_calculate_employee_summary(self):
        """Test employee-wise summary calculation."""
        emp_summary = self.reporter.calculate_employee_summary()
        
        self.assertFalse(emp_summary.empty)
        self.assertIn('Employee_ID', emp_summary.columns)
        self.assertIn('Attendance_Rate_%', emp_summary.columns)
    
    def test_identify_missing_data(self):
        """Test missing data identification."""
        missing_report = self.reporter.identify_missing_data()
        
        self.assertFalse(missing_report.empty)
        self.assertIn('Column', missing_report.columns)
        self.assertIn('Missing_Count', missing_report.columns)


class TestUtilities(unittest.TestCase):
    """Test cases for utility functions."""
    
    def test_validate_dataframe_columns(self):
        """Test DataFrame column validation."""
        df = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
        
        # Test with all required columns present
        is_valid, missing = validate_dataframe_columns(df, ['A', 'B'])
        self.assertTrue(is_valid)
        self.assertEqual(len(missing), 0)
        
        # Test with missing column
        is_valid, missing = validate_dataframe_columns(df, ['A', 'B', 'C'])
        self.assertFalse(is_valid)
        self.assertEqual(missing, ['C'])


def run_tests():
    """Run all test suites."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test cases
    suite.addTests(loader.loadTestsFromTestCase(TestAttendanceConsolidator))
    suite.addTests(loader.loadTestsFromTestCase(TestReportGenerator))
    suite.addTests(loader.loadTestsFromTestCase(TestUtilities))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == '__main__':
    run_tests()
