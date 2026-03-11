# GitHub Setup Guide

## Step 1: Initialize Git Repository

Navigate to the project directory and initialize git:

```bash
cd "c:\Users\kesarivishnu\source\Sai\HR-Data-Reporting-Automation"
git init
```

## Step 2: Add All Files

```bash
git add .
```

## Step 3: Create Initial Commit

```bash
git commit -m "Initial commit: HR Data Reporting Automation v1.0"
```

## Step 4: Create GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click the **"+"** icon in the top right
3. Select **"New repository"**
4. Name it: `HR-Data-Reporting-Automation`
5. Add description: `Python automation for consolidating training attendance data from Excel files and generating summary reports`
6. Choose **Public** or **Private**
7. **DO NOT** initialize with README, .gitignore, or license (we already have these)
8. Click **"Create repository"**

## Step 5: Connect to GitHub

Replace `YOUR_USERNAME` with your GitHub username:

```bash
git remote add origin https://github.com/YOUR_USERNAME/HR-Data-Reporting-Automation.git
git branch -M main
git push -u origin main
```

## Step 6: Verify Upload

Visit your repository URL:
```
https://github.com/YOUR_USERNAME/HR-Data-Reporting-Automation
```

## What's Included in Git

✅ **Tracked Files:**
- Source code (`src/`)
- Configuration templates (`config/`)
- Tests
- Documentation
- Dependencies list
- Example scripts
- Directory structure (.gitkeep files)

❌ **Ignored Files (Not Pushed):**
- Generated data files (`data/raw/*.xlsx`, `data/processed/*.xlsx`)
- Log files (`logs/`)
- Python cache (`__pycache__/`)
- Virtual environment (`venv/`)
- IDE settings (`.vscode/`, `.idea/`)

This ensures your repository stays clean and professional!

## Optional: Add Repository Badges

Add these to the top of your README.md for a professional look:

```markdown
![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)
```

## Optional: Enable GitHub Features

### Enable Issues
Go to **Settings** → **General** → Check **"Issues"**

### Add Topics
Click the ⚙️ gear icon next to "About" and add topics:
- `python`
- `pandas`
- `excel`
- `automation`
- `data-processing`
- `hr-analytics`
- `reporting`

### Create Release
1. Go to **Releases** → **Create a new release**
2. Tag: `v1.0.0`
3. Title: `Initial Release v1.0.0`
4. Description: Add features and usage info

## Future Updates

To push updates to GitHub:

```bash
git add .
git commit -m "Description of changes"
git push
```

## Collaboration

Share this URL with collaborators:
```
https://github.com/YOUR_USERNAME/HR-Data-Reporting-Automation
```

They can clone it with:
```bash
git clone https://github.com/YOUR_USERNAME/HR-Data-Reporting-Automation.git
```
