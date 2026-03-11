"""
HR Data Reporting Automation - Main Entry Point

This script orchestrates the consolidation of training attendance data
from multiple Excel files and generates comprehensive summary reports.
"""

import os
import sys
from datetime import datetime
from src.consolidate_data import AttendanceConsolidator
from src.report_generator import ReportGenerator
from src.utils import setup_logging, load_config, ensure_directories


def main():
    """
    Main execution function for HR data reporting automation.
    """
    # Setup logging
    logger = setup_logging()
    logger.info("=" * 60)
    logger.info("HR Data Reporting Automation - Started")
    logger.info("=" * 60)
    
    try:
        # Load configuration
        config = load_config()
        logger.info("Configuration loaded successfully")
        
        # Ensure required directories exist
        ensure_directories(config)
        
        # Initialize consolidator
        input_dir = config.get('input_directory', 'data/raw/')
        output_dir = config.get('output_directory', 'data/processed/')
        
        logger.info(f"Input directory: {input_dir}")
        logger.info(f"Output directory: {output_dir}")
        
        # Consolidate attendance data
        logger.info("Starting data consolidation...")
        consolidator = AttendanceConsolidator(input_dir=input_dir, config=config)
        consolidated_df = consolidator.consolidate_files()
        
        if consolidated_df.empty:
            logger.warning("No data found to consolidate. Please check input directory.")
            return
        
        logger.info(f"Successfully consolidated {len(consolidated_df)} records from "
                   f"{consolidator.files_processed} files")
        
        # Generate reports
        logger.info("Generating reports...")
        reporter = ReportGenerator(consolidated_df, config=config)
        
        # Generate timestamp for output files
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Generate consolidated data export
        consolidated_output = os.path.join(
            output_dir, 
            f'consolidated_attendance_{timestamp}.xlsx'
        )
        reporter.save_consolidated_data(consolidated_output)
        logger.info(f"Consolidated data saved to: {consolidated_output}")
        
        # Generate summary report
        summary_output = os.path.join(
            output_dir,
            f'summary_report_{timestamp}.xlsx'
        )
        reporter.generate_summary_report(summary_output)
        logger.info(f"Summary report saved to: {summary_output}")
        
        # Generate analytics report
        analytics_output = os.path.join(
            output_dir,
            f'analytics_report_{timestamp}.xlsx'
        )
        reporter.generate_analytics_report(analytics_output)
        logger.info(f"Analytics report saved to: {analytics_output}")
        
        logger.info("=" * 60)
        logger.info("HR Data Reporting Automation - Completed Successfully")
        logger.info("=" * 60)
        
    except FileNotFoundError as e:
        logger.error(f"File not found error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"An error occurred: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
