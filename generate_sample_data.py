"""
Sample Data Generator

This script generates sample training attendance data for testing
the HR Data Reporting Automation system.
"""

import pandas as pd
from datetime import datetime, timedelta
import random
import os
from pathlib import Path


def generate_sample_data(num_employees=20, num_trainings=5, output_dir='data/raw/'):
    """
    Generate sample training attendance data.
    
    Args:
        num_employees: Number of unique employees
        num_trainings: Number of training sessions
        output_dir: Directory to save sample files
    """
    # Ensure output directory exists
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Sample data pools
    departments = ['IT', 'HR', 'Finance', 'Operations', 'Marketing', 'Sales']
    training_names = [
        'Safety and Compliance Training',
        'Leadership Development Program',
        'Technical Skills Workshop',
        'Communication Excellence',
        'Diversity and Inclusion',
        'Project Management Basics',
        'Customer Service Excellence',
        'Data Analytics Fundamentals'
    ]
    
    first_names = ['John', 'Jane', 'Michael', 'Sarah', 'David', 'Emily', 'Robert', 'Lisa',
                   'James', 'Mary', 'William', 'Jennifer', 'Richard', 'Patricia', 'Thomas']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
                  'Davis', 'Rodriguez', 'Martinez', 'Anderson', 'Taylor', 'Thomas', 'Moore']
    
    # Generate employee list
    employees = []
    for i in range(num_employees):
        emp_id = f'E{str(i+1).zfill(3)}'
        emp_name = f"{random.choice(first_names)} {random.choice(last_names)}"
        dept = random.choice(departments)
        employees.append({'id': emp_id, 'name': emp_name, 'department': dept})
    
    # Generate multiple Excel files (simulating data from different sources)
    base_date = datetime(2026, 1, 1)
    
    for training_idx in range(num_trainings):
        training_name = random.choice(training_names)
        training_date = base_date + timedelta(days=training_idx * 14)
        training_duration = random.choice([2, 4, 8])
        
        records = []
        # Random subset of employees attend each training
        attending_employees = random.sample(employees, k=random.randint(10, num_employees))
        
        for emp in attending_employees:
            # 85% attendance rate
            status = 'Present' if random.random() < 0.85 else 'Absent'
            
            records.append({
                'Employee_ID': emp['id'],
                'Employee_Name': emp['name'],
                'Training_Name': training_name,
                'Training_Date': training_date.strftime('%Y-%m-%d'),
                'Attendance_Status': status,
                'Department': emp['department'],
                'Training_Duration': training_duration
            })
        
        # Create DataFrame and save to Excel
        df = pd.DataFrame(records)
        filename = f'training_data_{training_idx + 1}_{training_date.strftime("%Y%m%d")}.xlsx'
        output_path = os.path.join(output_dir, filename)
        
        df.to_excel(output_path, index=False, sheet_name='Training Attendance')
        print(f"Created: {output_path} ({len(df)} records)")
    
    print(f"\nSample data generation complete!")
    print(f"Generated {num_trainings} files with training attendance data")
    print(f"Files saved to: {output_dir}")


def generate_data_with_variations(output_dir='data/raw/'):
    """
    Generate sample data with column name variations to test standardization.
    """
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # File 1: Standard column names
    data1 = {
        'Employee_ID': ['E001', 'E002', 'E003'],
        'Employee_Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'Training_Name': ['Excel Basics', 'Excel Basics', 'Excel Basics'],
        'Training_Date': ['2026-02-15', '2026-02-15', '2026-02-15'],
        'Attendance_Status': ['Present', 'Present', 'Absent'],
        'Department': ['Finance', 'IT', 'HR'],
        'Training_Duration': [3, 3, 3]
    }
    pd.DataFrame(data1).to_excel(
        os.path.join(output_dir, 'training_standard_format.xlsx'),
        index=False
    )
    
    # File 2: Alternative column names
    data2 = {
        'Employee ID': ['E004', 'E005', 'E006'],
        'Name': ['Alice Williams', 'Charlie Brown', 'Diana Prince'],
        'Course': ['PowerPoint Mastery', 'PowerPoint Mastery', 'PowerPoint Mastery'],
        'Date': ['2026-02-20', '2026-02-20', '2026-02-20'],
        'Status': ['P', 'Present', 'A'],
        'Dept': ['Operations', 'Marketing', 'Sales'],
        'Hours': [2, 2, 2]
    }
    pd.DataFrame(data2).to_excel(
        os.path.join(output_dir, 'training_alternate_format.xlsx'),
        index=False
    )
    
    print("Generated files with column name variations for testing")


if __name__ == '__main__':
    print("=" * 60)
    print("HR Data Reporting - Sample Data Generator")
    print("=" * 60)
    
    # Generate standard sample data
    generate_sample_data(num_employees=25, num_trainings=6)
    
    # Generate data with variations
    print("\nGenerating test data with column variations...")
    generate_data_with_variations()
    
    print("\n" + "=" * 60)
    print("All sample data generated successfully!")
    print("You can now run: python main.py")
    print("=" * 60)
