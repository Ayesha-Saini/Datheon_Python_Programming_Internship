# Automated File Organizer & Cleanup Utility

A Python-based desktop file organization utility developed as part of the Datheon Python Programming Internship.

## Features

- Automatically identifies files by their extensions.
- Creates category folders dynamically.
- Organizes Documents, Images, Videos, Archives, Code and Others.
- Moves files using Python's shutil module.
- Prevents filename collisions by generating unique filenames.
- Handles permission errors and file operation exceptions.
- Provides dry-run mode to preview file movements.
- Displays a formatted execution summary.

## Project Structure

Task-3-File-Organizer/
├── organizer.py
├── README.md
└── sample_files/
    ├── Archives/
    ├── Code/
    ├── Documents/
    ├── Images/
    └── Videos/

## Requirements

- Python 3.x
- os module
- shutil module
- pathlib module
- argparse module

## How to Run

### 1. Preview file organization

python3 organizer.py ~/Downloads

### 2. Organize files

python3 organizer.py ~/Downloads --apply

### 3. Organize a specific directory

python3 organizer.py /path/to/directory --apply

## Supported Categories

| Category | Extensions |
|---|---|
| Documents | PDF, DOCX, TXT, XLSX, CSV |
| Images | JPG, JPEG, PNG, GIF, SVG |
| Videos | MP4, MKV, MOV, AVI |
| Archives | ZIP, RAR, 7Z, TAR, GZ |
| Code | PY, JAVA, C, CPP, JS, HTML, CSS |
| Others | Unrecognized extensions |

## Technologies Used

- Python
- os
- shutil
- pathlib
- argparse