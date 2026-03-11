"""
Setup configuration for HR Data Reporting Automation
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / 'README.md'
long_description = readme_file.read_text(encoding='utf-8') if readme_file.exists() else ''

setup(
    name='hr-data-reporting-automation',
    version='1.0.0',
    author='HR Analytics Team',
    author_email='hr-analytics@example.com',
    description='Automated training attendance data consolidation and reporting',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/HR-Data-Reporting-Automation',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'Topic :: Office/Business',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.8',
    install_requires=[
        'pandas>=2.0.0',
        'openpyxl>=3.1.0',
        'xlrd>=2.0.1',
        'pyyaml>=6.0',
        'numpy>=1.24.0',
        'python-dateutil>=2.8.2',
    ],
    extras_require={
        'dev': [
            'pytest>=7.4.0',
            'pytest-cov>=4.1.0',
            'black>=23.0.0',
            'flake8>=6.0.0',
        ],
    },
    entry_points={
        'console_scripts': [
            'hr-reporting=main:main',
        ],
    },
    include_package_data=True,
    package_data={
        '': ['config/*.yaml'],
    },
)
