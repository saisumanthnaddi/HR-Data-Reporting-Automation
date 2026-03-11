"""
Report Generation Module

This module generates various summary reports and analytics
from consolidated training attendance data.
"""

import pandas as pd
from typing import Optional
import logging
from datetime import datetime


class ReportGenerator:
    """
    Generates summary reports and analytics from attendance data.
    """
    
    def __init__(self, data: pd.DataFrame, config: Optional[dict] = None):
        """
        Initialize the ReportGenerator.
        
        Args:
            data: Consolidated attendance DataFrame
            config: Configuration dictionary
        """
        self.data = data.copy()
        self.config = config or {}
        self.logger = logging.getLogger(__name__)
    
    def save_consolidated_data(self, output_path: str):
        """
        Save consolidated data to Excel file.
        
        Args:
            output_path: Path to save the consolidated data
        """
        try:
            self.data.to_excel(output_path, index=False, sheet_name='Consolidated Data')
            self.logger.info(f"Consolidated data saved to {output_path}")
        except Exception as e:
            self.logger.error(f"Error saving consolidated data: {e}")
            raise
    
    def calculate_attendance_summary(self) -> pd.DataFrame:
        """
        Calculate overall attendance summary statistics.
        
        Returns:
            DataFrame with summary statistics
        """
        if 'Attendance_Status' not in self.data.columns:
            self.logger.warning("Attendance_Status column not found")
            return pd.DataFrame()
        
        summary_stats = []
        
        # Overall statistics
        total_records = len(self.data)
        present_count = len(self.data[self.data['Attendance_Status'] == 'Present'])
        absent_count = len(self.data[self.data['Attendance_Status'] == 'Absent'])
        attendance_rate = (present_count / total_records * 100) if total_records > 0 else 0
        
        summary_stats.append({
            'Metric': 'Total Records',
            'Value': total_records
        })
        summary_stats.append({
            'Metric': 'Present',
            'Value': present_count
        })
        summary_stats.append({
            'Metric': 'Absent',
            'Value': absent_count
        })
        summary_stats.append({
            'Metric': 'Overall Attendance Rate (%)',
            'Value': round(attendance_rate, 2)
        })
        
        if 'Employee_ID' in self.data.columns:
            unique_employees = self.data['Employee_ID'].nunique()
            summary_stats.append({
                'Metric': 'Unique Employees',
                'Value': unique_employees
            })
        
        if 'Training_Name' in self.data.columns:
            unique_trainings = self.data['Training_Name'].nunique()
            summary_stats.append({
                'Metric': 'Unique Training Sessions',
                'Value': unique_trainings
            })
        
        if 'Department' in self.data.columns:
            unique_departments = self.data['Department'].nunique()
            summary_stats.append({
                'Metric': 'Departments',
                'Value': unique_departments
            })
        
        return pd.DataFrame(summary_stats)
    
    def calculate_department_summary(self) -> pd.DataFrame:
        """
        Calculate attendance summary by department.
        
        Returns:
            DataFrame with department-wise statistics
        """
        if 'Department' not in self.data.columns or 'Attendance_Status' not in self.data.columns:
            self.logger.warning("Required columns not found for department summary")
            return pd.DataFrame()
        
        dept_summary = self.data.groupby('Department').agg({
            'Employee_ID': 'count',
            'Attendance_Status': lambda x: (x == 'Present').sum()
        }).rename(columns={
            'Employee_ID': 'Total_Sessions',
            'Attendance_Status': 'Present_Count'
        })
        
        dept_summary['Absent_Count'] = dept_summary['Total_Sessions'] - dept_summary['Present_Count']
        dept_summary['Attendance_Rate_%'] = (
            dept_summary['Present_Count'] / dept_summary['Total_Sessions'] * 100
        ).round(2)
        
        dept_summary = dept_summary.reset_index()
        dept_summary = dept_summary.sort_values('Attendance_Rate_%', ascending=False)
        
        return dept_summary
    
    def calculate_employee_summary(self) -> pd.DataFrame:
        """
        Calculate attendance summary by employee.
        
        Returns:
            DataFrame with employee-wise statistics
        """
        required_cols = ['Employee_ID', 'Attendance_Status']
        if not all(col in self.data.columns for col in required_cols):
            self.logger.warning("Required columns not found for employee summary")
            return pd.DataFrame()
        
        emp_summary = self.data.groupby('Employee_ID').agg({
            'Employee_Name': 'first' if 'Employee_Name' in self.data.columns else lambda x: 'N/A',
            'Department': 'first' if 'Department' in self.data.columns else lambda x: 'N/A',
            'Attendance_Status': [
                ('Total_Sessions', 'count'),
                ('Present_Count', lambda x: (x == 'Present').sum()),
                ('Absent_Count', lambda x: (x == 'Absent').sum())
            ]
        })
        
        # Flatten column names
        emp_summary.columns = ['Employee_Name', 'Department', 'Total_Sessions', 
                               'Present_Count', 'Absent_Count']
        
        emp_summary['Attendance_Rate_%'] = (
            emp_summary['Present_Count'] / emp_summary['Total_Sessions'] * 100
        ).round(2)
        
        emp_summary = emp_summary.reset_index()
        emp_summary = emp_summary.sort_values('Attendance_Rate_%', ascending=False)
        
        return emp_summary
    
    def calculate_training_summary(self) -> pd.DataFrame:
        """
        Calculate attendance summary by training session.
        
        Returns:
            DataFrame with training-wise statistics
        """
        if 'Training_Name' not in self.data.columns or 'Attendance_Status' not in self.data.columns:
            self.logger.warning("Required columns not found for training summary")
            return pd.DataFrame()
        
        training_summary = self.data.groupby('Training_Name').agg({
            'Employee_ID': 'count',
            'Attendance_Status': lambda x: (x == 'Present').sum(),
            'Training_Date': 'first' if 'Training_Date' in self.data.columns else lambda x: 'N/A',
            'Training_Duration': 'first' if 'Training_Duration' in self.data.columns else lambda x: 0
        }).rename(columns={
            'Employee_ID': 'Total_Participants',
            'Attendance_Status': 'Present_Count',
            'Training_Date': 'First_Session_Date',
            'Training_Duration': 'Duration_Hours'
        })
        
        training_summary['Absent_Count'] = (
            training_summary['Total_Participants'] - training_summary['Present_Count']
        )
        training_summary['Attendance_Rate_%'] = (
            training_summary['Present_Count'] / training_summary['Total_Participants'] * 100
        ).round(2)
        
        training_summary = training_summary.reset_index()
        training_summary = training_summary.sort_values('Attendance_Rate_%', ascending=False)
        
        return training_summary
    
    def identify_missing_data(self) -> pd.DataFrame:
        """
        Identify records with missing critical information.
        
        Returns:
            DataFrame with missing data report
        """
        missing_report = []
        
        critical_columns = ['Employee_ID', 'Employee_Name', 'Training_Name', 
                           'Training_Date', 'Attendance_Status']
        
        for col in critical_columns:
            if col in self.data.columns:
                missing_count = self.data[col].isna().sum()
                missing_pct = (missing_count / len(self.data) * 100) if len(self.data) > 0 else 0
                
                missing_report.append({
                    'Column': col,
                    'Missing_Count': missing_count,
                    'Missing_Percentage': round(missing_pct, 2)
                })
        
        return pd.DataFrame(missing_report)
    
    def generate_summary_report(self, output_path: str):
        """
        Generate comprehensive summary report with multiple sheets.
        
        Args:
            output_path: Path to save the summary report
        """
        try:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Overall summary
                overall_summary = self.calculate_attendance_summary()
                if not overall_summary.empty:
                    overall_summary.to_excel(writer, sheet_name='Overall Summary', index=False)
                
                # Department summary
                dept_summary = self.calculate_department_summary()
                if not dept_summary.empty:
                    dept_summary.to_excel(writer, sheet_name='Department Summary', index=False)
                
                # Employee summary
                emp_summary = self.calculate_employee_summary()
                if not emp_summary.empty:
                    emp_summary.to_excel(writer, sheet_name='Employee Summary', index=False)
                
                # Training summary
                training_summary = self.calculate_training_summary()
                if not training_summary.empty:
                    training_summary.to_excel(writer, sheet_name='Training Summary', index=False)
                
                # Missing data report
                missing_report = self.identify_missing_data()
                if not missing_report.empty:
                    missing_report.to_excel(writer, sheet_name='Missing Data', index=False)
            
            self.logger.info(f"Summary report generated: {output_path}")
            
        except Exception as e:
            self.logger.error(f"Error generating summary report: {e}")
            raise
    
    def generate_analytics_report(self, output_path: str):
        """
        Generate advanced analytics report with trends and insights.
        
        Args:
            output_path: Path to save the analytics report
        """
        try:
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Monthly trend analysis
                if 'Training_Date' in self.data.columns:
                    monthly_data = self.data.copy()
                    monthly_data['Month'] = pd.to_datetime(
                        monthly_data['Training_Date'], 
                        errors='coerce'
                    ).dt.to_period('M')
                    
                    monthly_trend = monthly_data.groupby('Month').agg({
                        'Employee_ID': 'count',
                        'Attendance_Status': lambda x: (x == 'Present').sum()
                    }).rename(columns={
                        'Employee_ID': 'Total_Sessions',
                        'Attendance_Status': 'Present_Count'
                    })
                    
                    monthly_trend['Attendance_Rate_%'] = (
                        monthly_trend['Present_Count'] / monthly_trend['Total_Sessions'] * 100
                    ).round(2)
                    
                    monthly_trend = monthly_trend.reset_index()
                    monthly_trend['Month'] = monthly_trend['Month'].astype(str)
                    monthly_trend.to_excel(writer, sheet_name='Monthly Trend', index=False)
                
                # Top performers (highest attendance rate)
                emp_summary = self.calculate_employee_summary()
                if not emp_summary.empty:
                    top_performers = emp_summary.head(20)
                    top_performers.to_excel(writer, sheet_name='Top Performers', index=False)
                
                # Bottom performers (lowest attendance rate)
                if not emp_summary.empty:
                    bottom_performers = emp_summary.tail(20).sort_values('Attendance_Rate_%')
                    bottom_performers.to_excel(writer, sheet_name='Needs Attention', index=False)
            
            self.logger.info(f"Analytics report generated: {output_path}")
            
        except Exception as e:
            self.logger.error(f"Error generating analytics report: {e}")
            raise
