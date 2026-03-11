"""
Utility Functions Module

This module provides utility functions for logging, configuration management,
and file operations.
"""

import os
import logging
import yaml
from pathlib import Path
from typing import Dict, Any
from datetime import datetime


def setup_logging(log_level: str = 'INFO') -> logging.Logger:
    """
    Setup logging configuration for the application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        Configured logger instance
    """
    # Create logs directory if it doesn't exist
    log_dir = Path('logs')
    log_dir.mkdir(exist_ok=True)
    
    # Create log filename with timestamp
    log_filename = log_dir / f"hr_reporting_{datetime.now().strftime('%Y%m%d')}.log"
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger('HRReporting')
    return logger


def load_config(config_path: str = 'config/config.yaml') -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    
    Args:
        config_path: Path to configuration file
    
    Returns:
        Configuration dictionary
    """
    config_file = Path(config_path)
    
    # Default configuration
    default_config = {
        'input_directory': 'data/raw/',
        'output_directory': 'data/processed/',
        'date_format': '%Y-%m-%d',
        'column_mapping': {
            'Employee_ID': ['Employee_ID', 'Employee ID', 'EmpID', 'ID'],
            'Employee_Name': ['Employee_Name', 'Employee Name', 'Name', 'EmpName'],
            'Training_Name': ['Training_Name', 'Training Name', 'Training', 'Course'],
            'Training_Date': ['Training_Date', 'Training Date', 'Date', 'Date of Training'],
            'Attendance_Status': ['Attendance_Status', 'Attendance Status', 'Status', 'Attendance'],
            'Department': ['Department', 'Dept', 'Division'],
            'Training_Duration': ['Training_Duration', 'Duration', 'Hours', 'Duration (Hours)']
        }
    }
    
    # Load from file if exists
    if config_file.exists():
        try:
            with open(config_file, 'r') as f:
                file_config = yaml.safe_load(f)
                if file_config:
                    default_config.update(file_config)
        except Exception as e:
            logging.warning(f"Error loading config file: {e}. Using defaults.")
    
    return default_config


def ensure_directories(config: Dict[str, Any]):
    """
    Ensure all required directories exist.
    
    Args:
        config: Configuration dictionary
    """
    required_dirs = [
        config.get('input_directory', 'data/raw/'),
        config.get('output_directory', 'data/processed/'),
        'logs',
        'config'
    ]
    
    for dir_path in required_dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)


def validate_dataframe_columns(df, required_columns: list) -> tuple:
    """
    Validate that a DataFrame contains required columns.
    
    Args:
        df: pandas DataFrame to validate
        required_columns: List of required column names
    
    Returns:
        Tuple of (is_valid: bool, missing_columns: list)
    """
    missing_columns = [col for col in required_columns if col not in df.columns]
    is_valid = len(missing_columns) == 0
    return is_valid, missing_columns


def format_number(number: float, decimal_places: int = 2) -> str:
    """
    Format a number with specified decimal places.
    
    Args:
        number: Number to format
        decimal_places: Number of decimal places
    
    Returns:
        Formatted number string
    """
    return f"{number:,.{decimal_places}f}"


def get_file_info(file_path: str) -> Dict[str, Any]:
    """
    Get information about a file.
    
    Args:
        file_path: Path to the file
    
    Returns:
        Dictionary with file information
    """
    path = Path(file_path)
    
    if not path.exists():
        return {'exists': False}
    
    stat = path.stat()
    
    return {
        'exists': True,
        'name': path.name,
        'size_bytes': stat.st_size,
        'size_mb': round(stat.st_size / (1024 * 1024), 2),
        'modified': datetime.fromtimestamp(stat.st_mtime),
        'created': datetime.fromtimestamp(stat.st_ctime)
    }


def create_sample_data(output_path: str = 'data/raw/sample_training_data.xlsx'):
    """
    Create a sample Excel file with training attendance data for testing.
    
    Args:
        output_path: Path where sample file will be created
    """
    import pandas as pd
    from datetime import timedelta
    
    # Sample data
    sample_data = {
        'Employee_ID': ['E001', 'E002', 'E003', 'E004', 'E005', 'E001', 'E002', 'E003'],
        'Employee_Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Williams', 
                         'Charlie Brown', 'John Doe', 'Jane Smith', 'Bob Johnson'],
        'Training_Name': ['Safety Training', 'Safety Training', 'Safety Training', 
                         'Safety Training', 'Safety Training', 'Leadership Development',
                         'Leadership Development', 'Leadership Development'],
        'Training_Date': [
            datetime(2026, 3, 1), datetime(2026, 3, 1), datetime(2026, 3, 1),
            datetime(2026, 3, 1), datetime(2026, 3, 1), datetime(2026, 3, 5),
            datetime(2026, 3, 5), datetime(2026, 3, 5)
        ],
        'Attendance_Status': ['Present', 'Present', 'Absent', 'Present', 'Present',
                             'Present', 'Absent', 'Present'],
        'Department': ['IT', 'HR', 'Finance', 'IT', 'Operations', 'IT', 'HR', 'Finance'],
        'Training_Duration': [4, 4, 4, 4, 4, 8, 8, 8]
    }
    
    df = pd.DataFrame(sample_data)
    
    # Ensure directory exists
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Save to Excel
    df.to_excel(output_path, index=False, sheet_name='Training Attendance')
    
    logging.info(f"Sample data created at: {output_path}")


def export_to_csv(df, output_path: str):
    """
    Export DataFrame to CSV file.
    
    Args:
        df: pandas DataFrame
        output_path: Output CSV file path
    """
    try:
        df.to_csv(output_path, index=False, encoding='utf-8')
        logging.info(f"Data exported to CSV: {output_path}")
    except Exception as e:
        logging.error(f"Error exporting to CSV: {e}")
        raise
