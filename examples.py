"""
Example Usage Script

Demonstrates various ways to use the HR Data Reporting Automation system.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.consolidate_data import AttendanceConsolidator
from src.report_generator import ReportGenerator
from src.utils import setup_logging, load_config, create_sample_data
import pandas as pd


def example1_basic_usage():
    """
    Example 1: Basic usage - consolidate and generate reports
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60)
    
    # Setup
    logger = setup_logging()
    logger.info("Running basic usage example...")
    
    # Consolidate data
    consolidator = AttendanceConsolidator(input_dir='data/raw/')
    df = consolidator.consolidate_files()
    
    if not df.empty:
        print(f"\nConsolidated {len(df)} records")
        print(f"Columns: {list(df.columns)}")
        
        # Generate reports
        reporter = ReportGenerator(df)
        reporter.generate_summary_report('data/processed/example1_summary.xlsx')
        print("Summary report generated: data/processed/example1_summary.xlsx")
    else:
        print("No data found!")


def example2_custom_config():
    """
    Example 2: Using custom configuration
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Custom Configuration")
    print("="*60)
    
    # Load and modify configuration
    config = load_config()
    config['input_directory'] = 'data/raw/'
    config['output_directory'] = 'data/processed/'
    
    print(f"Input directory: {config['input_directory']}")
    print(f"Output directory: {config['output_directory']}")
    
    # Use custom config
    consolidator = AttendanceConsolidator(input_dir=config['input_directory'], config=config)
    df = consolidator.consolidate_files()
    
    if not df.empty:
        print(f"Processed {consolidator.files_processed} files")


def example3_data_analysis():
    """
    Example 3: Custom data analysis
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Custom Data Analysis")
    print("="*60)
    
    # Get consolidated data
    consolidator = AttendanceConsolidator(input_dir='data/raw/')
    df = consolidator.consolidate_files()
    
    if df.empty:
        print("No data available for analysis")
        return
    
    # Custom analysis
    print("\nCustom Analysis Results:")
    print("-" * 40)
    
    if 'Department' in df.columns and 'Attendance_Status' in df.columns:
        # Calculate attendance by department
        dept_stats = df[df['Attendance_Status'] == 'Present'].groupby('Department').size()
        print("\nAttendance Count by Department:")
        print(dept_stats)
    
    if 'Training_Name' in df.columns:
        # Most popular training
        popular_trainings = df['Training_Name'].value_counts().head(5)
        print("\nTop 5 Most Popular Trainings:")
        print(popular_trainings)
    
    if 'Training_Date' in df.columns:
        # Date range
        df['Training_Date'] = pd.to_datetime(df['Training_Date'], errors='coerce')
        date_range = f"{df['Training_Date'].min()} to {df['Training_Date'].max()}"
        print(f"\nDate Range: {date_range}")


def example4_export_formats():
    """
    Example 4: Export data in different formats
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Export in Different Formats")
    print("="*60)
    
    # Get data
    consolidator = AttendanceConsolidator(input_dir='data/raw/')
    df = consolidator.consolidate_files()
    
    if df.empty:
        print("No data to export")
        return
    
    # Export to CSV
    csv_path = 'data/processed/consolidated_data.csv'
    df.to_csv(csv_path, index=False)
    print(f"Exported to CSV: {csv_path}")
    
    # Export to Excel with formatting
    excel_path = 'data/processed/consolidated_data_formatted.xlsx'
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='All Data', index=False)
        
        # Add summary statistics
        summary = df.describe(include='all')
        summary.to_excel(writer, sheet_name='Statistics')
    
    print(f"Exported to Excel: {excel_path}")


def example5_filtering_data():
    """
    Example 5: Filter and analyze specific data
    """
    print("\n" + "="*60)
    print("EXAMPLE 5: Filtering and Targeted Analysis")
    print("="*60)
    
    # Get data
    consolidator = AttendanceConsolidator(input_dir='data/raw/')
    df = consolidator.consolidate_files()
    
    if df.empty:
        print("No data available")
        return
    
    # Filter by date range
    if 'Training_Date' in df.columns:
        df['Training_Date'] = pd.to_datetime(df['Training_Date'], errors='coerce')
        recent_data = df[df['Training_Date'] >= '2026-02-01']
        print(f"\nRecords from Feb 2026 onwards: {len(recent_data)}")
    
    # Filter by department
    if 'Department' in df.columns:
        it_dept = df[df['Department'] == 'IT']
        print(f"IT Department records: {len(it_dept)}")
    
    # Filter by attendance status
    if 'Attendance_Status' in df.columns:
        present_only = df[df['Attendance_Status'] == 'Present']
        print(f"Present attendance records: {len(present_only)}")
        
        # Calculate attendance rate
        total = len(df)
        present = len(present_only)
        rate = (present / total * 100) if total > 0 else 0
        print(f"Overall attendance rate: {rate:.2f}%")


def main():
    """
    Run all examples
    """
    print("\n" + "="*70)
    print(" HR DATA REPORTING AUTOMATION - USAGE EXAMPLES")
    print("="*70)
    
    # Check if sample data exists, if not create it
    sample_file = Path('data/raw')
    if not list(sample_file.glob('*.xlsx')):
        print("\nNo sample data found. Generating sample data...")
        create_sample_data()
    
    # Run examples
    try:
        example1_basic_usage()
        example2_custom_config()
        example3_data_analysis()
        example4_export_formats()
        example5_filtering_data()
        
        print("\n" + "="*70)
        print(" ALL EXAMPLES COMPLETED SUCCESSFULLY!")
        print("="*70)
        print("\nCheck the 'data/processed/' directory for generated reports.")
        
    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
