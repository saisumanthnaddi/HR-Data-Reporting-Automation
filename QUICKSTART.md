# Quick Start Guide

## Getting Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Generate Sample Data (Optional)
If you want to test the system with sample data:
```bash
python generate_sample_data.py
```

This creates sample Excel files in `data/raw/` directory.

### Step 3: Run the Application
```bash
python main.py
```

### Step 4: View Results
Check the `data/processed/` directory for generated reports:
- `consolidated_attendance_*.xlsx` - All training records combined
- `summary_report_*.xlsx` - Multiple sheets with statistics
- `analytics_report_*.xlsx` - Trends and insights

## Using Your Own Data

1. Place your Excel files in `data/raw/` directory
2. Ensure your Excel files have these columns (or similar):
   - Employee ID
   - Employee Name
   - Training Name
   - Training Date
   - Attendance Status (Present/Absent)
   - Department
   - Training Duration (hours)

3. Run `python main.py`

## Customization

Edit `config/config.yaml` to customize:
- Input/output directories
- Column name mappings
- Report settings

## Troubleshooting

**No files found?**
- Check that Excel files are in `data/raw/`
- Ensure files have `.xlsx` or `.xls` extension

**Column errors?**
- Update `config/config.yaml` with your column names
- Check the column_mapping section

**Need help?**
- Check the logs in `logs/` directory
- Review the full README.md

## Example Output

After running, you'll see:
```
HR Data Reporting Automation - Started
Successfully consolidated 150 records from 5 files
Consolidated data saved to: data/processed/consolidated_attendance_20260311_143022.xlsx
Summary report saved to: data/processed/summary_report_20260311_143022.xlsx
Analytics report saved to: data/processed/analytics_report_20260311_143022.xlsx
HR Data Reporting Automation - Completed Successfully
```

Enjoy automated reporting! 🎉
