# Student Management System

A Python-based command-line interface (CLI) application for managing student records using Google Sheets as the database. It allows you to perform basic CRUD (Create, Read, Update, Delete) operations directly on a Google Spreadsheet.

## Features

- **Add Student**: Insert new student records (ID, Name, Email, Course, Grade) into the database.
- **View All Students**: Retrieve and display all student records in a formatted table.
- **View Single Student**: Search for a specific student using their Student ID.
- **Update Student**: Modify existing student details (Name, Email, Course, Grade).
- **Delete Student**: Remove a student record from the database.

## Prerequisites

- Python 3.x
- `gspread` library: A Python API for Google Sheets.

## Installation

1. Clone or download this repository.
2. Install the required dependencies:
   ```bash
   pip install gspread python-dotenv
   ```
3. Ensure you have your Google Service Account credentials JSON file. Place it in the project directory, but **do not** commit it to version control (it is ignored by `.gitignore`).
4. Share your target Google Sheet with the client email found in your Service Account credentials file and give it "Editor" permissions.

## Configuration

Before running the application, you must set up your environment variables. 

1. Create a `.env` file in the root directory.
2. Add your configuration details to the `.env` file:
   ```env
   CREDENTIALS_FILE=chatbot-485011-103c8c2fbcac.json
   SPREADSHEET_ID=your_spreadsheet_id_here
   SHEET_NAME=Sheet1
   ```
   - `CREDENTIALS_FILE`: Path to your Service Account JSON key file.
   - `SPREADSHEET_ID`: The ID of your Google Sheet (found in the sheet's URL).
   - `SHEET_NAME`: The name of the specific worksheet/tab you are using (e.g., "Sheet1").

## Usage

Run the `main.py` script from your terminal:

```bash
python main.py
```

Follow the on-screen interactive menu to manage student records.
