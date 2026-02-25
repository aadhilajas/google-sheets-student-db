import gspread
import time

# Configuration constants
from dotenv import load_dotenv
import os

load_dotenv()

CREDENTIALS_FILE = os.getenv("CREDENTIALS_FILE", "chatbot-485011-103c8c2fbcac.json")
SPREADSHEET_ID = os.getenv("SPREADSHEET_ID", "1zSEPGz674LV5s5ujWf5OS5xw5pGBm5H8bOcBnLuC63U") 
SHEET_NAME = os.getenv("SHEET_NAME", "Sheet1") # Ensure this matches the name of the tab in your worksheet

def get_worksheet():
    """Connect to Google Sheets and return the worksheet object."""
    try:
        gc = gspread.service_account(filename=CREDENTIALS_FILE)
        sh = gc.open_by_key(SPREADSHEET_ID)
        worksheet = sh.worksheet(SHEET_NAME)
        return worksheet
    except Exception as e:
        print(f"\n[ERROR] Failed to connect to Google Sheets: {e}")
        return None

def add_student(worksheet):
    print("\n--- ADD NEW STUDENT ---")
    student_id = input("Enter Student ID: ").strip()
    
    # Check if student exists
    records = worksheet.get_all_records(expected_headers=["Student ID", "Name", "Email", "Course", "Grade"])
    for row in records:
        if str(row.get("Student ID", "")) == student_id:
            print(f"\n[ERROR] Student with ID '{student_id}' already exists!")
            return
            
    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    course = input("Enter Course: ").strip()
    grade = input("Enter Grade: ").strip()
    
    try:
        worksheet.append_row([student_id, name, email, course, grade])
        print(f"\n[SUCCESS] Student '{name}' added successfully!")
    except Exception as e:
        print(f"\n[ERROR] Failed to add student: {e}")

def view_all_students(worksheet):
    print("\n--- ALL STUDENTS ---")
    try:
        records = worksheet.get_all_records()
        if not records:
            print("No students found in the database.")
            return
            
        print(f"{'ID':<10} | {'Name':<20} | {'Email':<30} | {'Course':<15} | {'Grade':<5}")
        print("-" * 88)
        for row in records:
            print(f"{str(row.get('Student ID', '')):<10} | {str(row.get('Name', '')):<20} | {str(row.get('Email', '')):<30} | {str(row.get('Course', '')):<15} | {str(row.get('Grade', '')):<5}")
    except Exception as e:
        print(f"\n[ERROR] Failed to retrieve students: {e}")

def view_single_student(worksheet):
    print("\n--- VIEW STUDENT ---")
    student_id = input("Enter Student ID to search: ").strip()
    
    try:
        records = worksheet.get_all_records()
        for row in records:
            if str(row.get("Student ID", "")) == student_id:
                print("\nStudent Details:")
                print(f"ID:     {row.get('Student ID', '')}")
                print(f"Name:   {row.get('Name', '')}")
                print(f"Email:  {row.get('Email', '')}")
                print(f"Course: {row.get('Course', '')}")
                print(f"Grade:  {row.get('Grade', '')}")
                return
                
        print(f"\n[ERROR] Student with ID '{student_id}' not found.")
    except Exception as e:
        print(f"\n[ERROR] Failed to search student: {e}")

def update_student(worksheet):
    print("\n--- UPDATE STUDENT ---")
    student_id = input("Enter Student ID to update: ").strip()
    
    try:
        # Find row by ID (assuming ID is in col 1)
        cell_list = worksheet.findall(student_id)
        target_row = None
        
        for cell in cell_list:
            if cell.col == 1:
                target_row = cell.row
                break
                
        if not target_row:
            print(f"\n[ERROR] Student with ID '{student_id}' not found.")
            return
            
        print("Enter new details (leave blank to keep current value):")
        # Fetch current values to handle empty inputs
        current_values = worksheet.row_values(target_row)
        # Pad list if sheet row has empty trailing columns
        while len(current_values) < 5:
            current_values.append("")
            
        new_name = input(f"Enter Name [{current_values[1]}]: ").strip()
        new_email = input(f"Enter Email [{current_values[2]}]: ").strip()
        new_course = input(f"Enter Course [{current_values[3]}]: ").strip()
        new_grade = input(f"Enter Grade [{current_values[4]}]: ").strip()
        
        # Use existing if blank
        new_name = new_name if new_name else current_values[1]
        new_email = new_email if new_email else current_values[2]
        new_course = new_course if new_course else current_values[3]
        new_grade = new_grade if new_grade else current_values[4]
        
        values_to_update = [[student_id, new_name, new_email, new_course, new_grade]]
        worksheet.update(range_name=f"A{target_row}:E{target_row}", values=values_to_update)
        print(f"\n[SUCCESS] Student '{student_id}' updated successfully!")
        
    except Exception as e:
        print(f"\n[ERROR] Failed to update student: {e}")

def delete_student(worksheet):
    print("\n--- DELETE STUDENT ---")
    student_id = input("Enter Student ID to delete: ").strip()
    
    confirm = input(f"Are you sure you want to delete student '{student_id}'? (y/n): ").strip().lower()
    if confirm != 'y':
        print("\nDeletion cancelled.")
        return
        
    try:
        cell_list = worksheet.findall(student_id)
        target_row = None
        
        for cell in cell_list:
            if cell.col == 1:
                target_row = cell.row
                break
                
        if not target_row:
            print(f"\n[ERROR] Student with ID '{student_id}' not found.")
            return
            
        worksheet.delete_rows(target_row)
        print(f"\n[SUCCESS] Student '{student_id}' deleted successfully!")
    except Exception as e:
        print(f"\n[ERROR] Failed to delete student: {e}")


def main_menu():
    print("Connecting to database...", end="", flush=True)
    worksheet = get_worksheet()
    
    if not worksheet:
        return
        
    print(" Connected!")
    
    while True:
        print("\n" + "="*40)
        print("       STUDENT MANAGEMENT SYSTEM")
        print("="*40)
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Single Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("="*40)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            add_student(worksheet)
        elif choice == '2':
            view_all_students(worksheet)
        elif choice == '3':
            view_single_student(worksheet)
        elif choice == '4':
            update_student(worksheet)
        elif choice == '5':
            delete_student(worksheet)
        elif choice == '6':
            print("\nExiting program. Goodbye!")
            break
        else:
            print("\n[ERROR] Invalid choice. Please enter a number between 1 and 6.")
            
        time.sleep(1) # Small pause to let user read messages

if __name__ == "__main__":
    main_menu()
