"""
Data Consolidation Module

This module handles reading and consolidating training attendance data
from multiple Excel files into a single DataFrame.
"""

import os
import pandas as pd
from pathlib import Path
from typing import List, Optional
import logging


class AttendanceConsolidator:
    """
    Consolidates training attendance data from multiple Excel files.
    """
    
    def __init__(self, input_dir: str = 'data/raw/', config: Optional[dict] = None):
        """
        Initialize the AttendanceConsolidator.
        
        Args:
            input_dir: Directory containing Excel files to process
            config: Configuration dictionary
        """
        self.input_dir = Path(input_dir)
        self.config = config or {}
        self.logger = logging.getLogger(__name__)
        self.files_processed = 0
        
        # Expected column mappings
        self.column_mapping = self.config.get('column_mapping', {
            'Employee_ID': ['Employee_ID', 'Employee ID', 'EmpID', 'ID'],
            'Employee_Name': ['Employee_Name', 'Employee Name', 'Name', 'EmpName'],
            'Training_Name': ['Training_Name', 'Training Name', 'Training', 'Course'],
            'Training_Date': ['Training_Date', 'Training Date', 'Date', 'Date of Training'],
            'Attendance_Status': ['Attendance_Status', 'Attendance Status', 'Status', 'Attendance'],
            'Department': ['Department', 'Dept', 'Division'],
            'Training_Duration': ['Training_Duration', 'Duration', 'Hours', 'Duration (Hours)']
        })
        
    def find_excel_files(self) -> List[Path]:
        """
        Find all Excel files in the input directory.
        
        Returns:
            List of Path objects for Excel files
        """
        if not self.input_dir.exists():
            self.logger.error(f"Input directory does not exist: {self.input_dir}")
            return []
        
        excel_files = list(self.input_dir.glob('*.xlsx')) + \
                     list(self.input_dir.glob('*.xls'))
        
        # Filter out temporary Excel files
        excel_files = [f for f in excel_files if not f.name.startswith('~$')]
        
        self.logger.info(f"Found {len(excel_files)} Excel files in {self.input_dir}")
        return excel_files
    
    def standardize_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize column names based on mapping configuration.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with standardized column names
        """
        df_copy = df.copy()
        
        for standard_name, possible_names in self.column_mapping.items():
            for col in df_copy.columns:
                if col.strip() in possible_names:
                    df_copy.rename(columns={col: standard_name}, inplace=True)
                    break
        
        return df_copy
    
    def read_excel_file(self, file_path: Path) -> Optional[pd.DataFrame]:
        """
        Read a single Excel file and return as DataFrame.
        
        Args:
            file_path: Path to Excel file
            
        Returns:
            DataFrame or None if reading fails
        """
        try:
            self.logger.info(f"Reading file: {file_path.name}")
            
            # Try reading the Excel file
            df = pd.read_excel(file_path, sheet_name=0)
            
            if df.empty:
                self.logger.warning(f"File {file_path.name} is empty")
                return None
            
            # Standardize column names
            df = self.standardize_columns(df)
            
            # Add source file information
            df['Source_File'] = file_path.name
            
            self.logger.info(f"Successfully read {len(df)} rows from {file_path.name}")
            return df
            
        except Exception as e:
            self.logger.error(f"Error reading file {file_path.name}: {e}")
            return None
    
    def validate_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Validate and clean the consolidated data.
        
        Args:
            df: Input DataFrame
            
        Returns:
            Validated and cleaned DataFrame
        """
        df_clean = df.copy()
        
        # Remove completely empty rows
        df_clean.dropna(how='all', inplace=True)
        
        # Convert date columns
        if 'Training_Date' in df_clean.columns:
            df_clean['Training_Date'] = pd.to_datetime(
                df_clean['Training_Date'], 
                errors='coerce'
            )
        
        # Standardize attendance status
        if 'Attendance_Status' in df_clean.columns:
            status_mapping = {
                'present': 'Present',
                'p': 'Present',
                'yes': 'Present',
                'absent': 'Absent',
                'a': 'Absent',
                'no': 'Absent'
            }
            df_clean['Attendance_Status'] = df_clean['Attendance_Status'].astype(str).str.lower()
            df_clean['Attendance_Status'] = df_clean['Attendance_Status'].map(status_mapping).fillna('Unknown')
        
        # Clean numeric columns
        if 'Training_Duration' in df_clean.columns:
            df_clean['Training_Duration'] = pd.to_numeric(
                df_clean['Training_Duration'], 
                errors='coerce'
            )
        
        # Remove leading/trailing whitespace from string columns
        string_columns = df_clean.select_dtypes(include=['object']).columns
        for col in string_columns:
            df_clean[col] = df_clean[col].astype(str).str.strip()
        
        self.logger.info(f"Data validation complete. {len(df_clean)} valid records")
        return df_clean
    
    def consolidate_files(self) -> pd.DataFrame:
        """
        Consolidate all Excel files in the input directory.
        
        Returns:
            Consolidated DataFrame with all attendance records
        """
        excel_files = self.find_excel_files()
        
        if not excel_files:
            self.logger.warning("No Excel files found to consolidate")
            return pd.DataFrame()
        
        all_dataframes = []
        
        for file_path in excel_files:
            df = self.read_excel_file(file_path)
            if df is not None:
                all_dataframes.append(df)
                self.files_processed += 1
        
        if not all_dataframes:
            self.logger.warning("No valid data found in any files")
            return pd.DataFrame()
        
        # Concatenate all DataFrames
        consolidated_df = pd.concat(all_dataframes, ignore_index=True)
        
        # Validate and clean the consolidated data
        consolidated_df = self.validate_data(consolidated_df)
        
        self.logger.info(f"Consolidation complete: {len(consolidated_df)} total records "
                        f"from {self.files_processed} files")
        
        return consolidated_df
