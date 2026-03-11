# HR Data Reporting Automation

A Python-based automation tool for consolidating training attendance data from multiple Excel files and generating comprehensive summary reports.

## Features

- 📊 **Multi-file Consolidation**: Automatically processes multiple Excel files from a directory
- 📈 **Summary Reports**: Generates detailed attendance statistics and insights
- 📝 **Export Capabilities**: Outputs consolidated data in Excel and CSV formats
- 🎯 **Attendance Analytics**: Calculates attendance rates, completion metrics, and employee participation
- ⚡ **Automated Processing**: Batch processing of training records with error handling

## Project Structure

```
HR-Data-Reporting-Automation/
├── src/
│   ├── consolidate_data.py    # Data consolidation logic
│   ├── report_generator.py    # Report generation module
│   └── utils.py                # Utility functions
├── data/
│   ├── raw/                    # Place input Excel files here
│   └── processed/              # Generated reports output here
├── config/
│   └── config.yaml             # Configuration settings
├── tests/
│   └── test_consolidation.py  # Unit tests
├── main.py                     # Main entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/HR-Data-Reporting-Automation.git
cd HR-Data-Reporting-Automation
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

1. Place your Excel attendance files in the `data/raw/` directory
2. Run the main script:

```bash
python main.py
```

3. Find generated reports in the `data/processed/` directory

### Advanced Usage

```python
from src.consolidate_data import AttendanceConsolidator
from src.report_generator import ReportGenerator

# Initialize consolidator
consolidator = AttendanceConsolidator(input_dir='data/raw/')
df = consolidator.consolidate_files()

# Generate reports
reporter = ReportGenerator(df)
reporter.generate_summary_report(output_path='data/processed/summary_report.xlsx')
```

## Input Data Format

Expected Excel file columns:
- `Employee_ID`: Unique employee identifier
- `Employee_Name`: Full name of employee
- `Training_Name`: Name of training session
- `Training_Date`: Date of training (YYYY-MM-DD)
- `Attendance_Status`: Present/Absent
- `Department`: Employee department
- `Training_Duration`: Duration in hours

## Output Reports

The tool generates:
1. **Consolidated Data**: All training records combined
2. **Summary Report**: Attendance statistics by department, employee, and training
3. **Attendance Rate Analysis**: Percentage calculations and trends
4. **Missing Data Report**: Identifies incomplete records

## Configuration

Modify `config/config.yaml` to customize:
- Input/output directories
- Report formats
- Date formats
- Column mappings

## Requirements

- Python 3.8+
- pandas >= 2.0.0
- openpyxl >= 3.1.0
- pyyaml >= 6.0

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Author

Developed for HR data analysis and reporting automation.

## Changelog

### Version 1.0.0 (2026-03-11)
- Initial release
- Multi-file Excel consolidation
- Automated summary report generation
- Department and employee-level analytics
