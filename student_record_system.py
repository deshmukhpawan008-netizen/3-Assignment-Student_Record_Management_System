"""
Student Record and Academic Management System - Version 3
Modular Programming and Persistent Data Management

This system provides comprehensive student record management with:
- Modular design using reusable functions
- Persistent data storage using file handling
- Exception handling for robust operation
- Report generation capabilities
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Any

# =============================================================================
# CONSTANTS AND CONFIGURATION
# =============================================================================

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "student_data")
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")
STUDENTS_FILE = os.path.join(DATA_DIR, "students.json")
REPORT_CARDS_FILE = os.path.join(DATA_DIR, "report_cards.json")

# Grade boundaries
GRADE_BOUNDARIES = {
    'A+': 90,
    'A': 80,
    'B+': 70,
    'B': 60,
    'C+': 50,
    'C': 40,
    'D': 30,
    'F': 0
}

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def ensure_directories():
    """Create necessary directories if they don't exist."""
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)

def validate_marks(marks: float) -> bool:
    """Validate that marks are within valid range (0-100). Handles non-numeric input gracefully."""
    try:
        return 0 <= float(marks) <= 100
    except (ValueError, TypeError):
        return False

def validate_roll_number(roll_number: str) -> bool:
    """Validate roll number format (alphanumeric, 4-10 characters)."""
    return roll_number.isalnum() and 4 <= len(roll_number) <= 10

def validate_name(name: str) -> bool:
    """Validate student name (non-empty, reasonable length)."""
    return bool(name.strip()) and len(name.strip()) <= 50

# =============================================================================
# FILE HANDLING FUNCTIONS
# =============================================================================

def save_data(students: Dict[str, Dict]) -> bool:
    """
    Save student records to JSON file.
    
    Args:
        students: Dictionary of student records
        
    Returns:
        True if successful, False otherwise
    """
    try:
        ensure_directories()
        with open(STUDENTS_FILE, 'w') as f:
            json.dump(students, f, indent=4, default=str)
        print(f"✓ Data saved successfully to {STUDENTS_FILE}")
        return True
    except PermissionError:
        print("✗ Error: Permission denied. Cannot write to file.")
        return False
    except Exception as e:
        print(f"✗ Error saving data: {e}")
        return False

def load_data() -> Dict[str, Dict]:
    """
    Load student records from JSON file.
    
    Returns:
        Dictionary of student records, empty dict if file doesn't exist or error
    """
    try:
        if not os.path.exists(STUDENTS_FILE):
            print("ℹ No existing data file found. Starting with empty records.")
            return {}
        
        with open(STUDENTS_FILE, 'r') as f:
            data = json.load(f)
        print(f"✓ Data loaded successfully from {STUDENTS_FILE}")
        print(f"  Loaded {len(data)} student record(s)")
        return data
    except json.JSONDecodeError:
        print("✗ Error: Corrupted data file. Starting with empty records.")
        return {}
    except PermissionError:
        print("✗ Error: Permission denied. Cannot read file.")
        return {}
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return {}

def save_report_card(report_card: Dict) -> bool:
    """Save a report card to the report cards file."""
    try:
        ensure_directories()
        report_cards = load_report_cards()
        report_cards.append(report_card)
        with open(REPORT_CARDS_FILE, 'w') as f:
            json.dump(report_cards, f, indent=4, default=str)
        return True
    except Exception as e:
        print(f"✗ Error saving report card: {e}")
        return False

def load_report_cards() -> List[Dict]:
    """Load all report cards from file."""
    try:
        if not os.path.exists(REPORT_CARDS_FILE):
            return []
        with open(REPORT_CARDS_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return []

# =============================================================================
# GRADE CALCULATION FUNCTIONS
# =============================================================================

def calculate_grade(average_marks: float) -> str:
    """
    Calculate letter grade based on average marks.
    
    Args:
        average_marks: Average marks (0-100)
        
    Returns:
        Letter grade string
    """
    for grade, boundary in GRADE_BOUNDARIES.items():
        if average_marks >= boundary:
            return grade
    return 'F'

def calculate_average(marks: List[float]) -> float:
    """
    Calculate average of marks using built-in functions.
    
    Args:
        marks: List of subject marks
        
    Returns:
        Average marks rounded to 2 decimal places
    """
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)

def calculate_highest(marks: List[float]) -> float:
    """Return highest marks using built-in max()."""
    return max(marks) if marks else 0.0

def calculate_lowest(marks: List[float]) -> float:
    """Return lowest marks using built-in min()."""
    return min(marks) if marks else 0.0

# =============================================================================
# STUDENT MANAGEMENT FUNCTIONS
# =============================================================================

def add_student(students: Dict[str, Dict]) -> bool:
    """
    Add a new student record.
    
    Args:
        students: Dictionary of existing students
        
    Returns:
        True if student added successfully
    """
    print("\n" + "="*50)
    print("ADD NEW STUDENT")
    print("="*50)
    
    try:
        # Get and validate roll number
        roll_number = input("Enter Roll Number: ").strip().upper()
        if not validate_roll_number(roll_number):
            raise ValueError("Invalid roll number. Must be 4-10 alphanumeric characters.")
        
        if roll_number in students:
            raise ValueError(f"Student with roll number {roll_number} already exists.")
        
        # Get and validate name
        name = input("Enter Student Name: ").strip()
        if not validate_name(name):
            raise ValueError("Invalid name. Must be 1-50 characters.")
        
        # Get and validate age
        age_input = input("Enter Age: ").strip()
        try:
            age = int(age_input)
            if not 10 <= age <= 30:
                raise ValueError
        except ValueError:
            raise ValueError("Invalid age. Must be between 10 and 30.")
        
        # Get and validate class/grade
        student_class = input("Enter Class/Grade: ").strip()
        if not student_class:
            raise ValueError("Class cannot be empty.")
        
        # Get marks for subjects
        subjects = {}
        print("\nEnter marks for subjects (press Enter to finish):")
        while True:
            subject = input("  Subject name (or Enter to finish): ").strip()
            if not subject:
                break
            
            marks_input = input(f"  Marks for {subject} (0-100): ").strip()
            try:
                marks = float(marks_input)
                if not validate_marks(marks):
                    raise ValueError
                subjects[subject] = marks
            except ValueError:
                print("  ✗ Invalid marks. Must be a number between 0 and 100.")
                continue
        
        if not subjects:
            raise ValueError("At least one subject with marks is required.")
        
        # Calculate average and grade
        marks_list = list(subjects.values())
        average = calculate_average(marks_list)
        grade = calculate_grade(average)
        
        # Create student record
        student = {
            "roll_number": roll_number,
            "name": name,
            "age": age,
            "class": student_class,
            "subjects": subjects,
            "average": average,
            "grade": grade,
            "date_added": datetime.now().isoformat(),
            "date_modified": datetime.now().isoformat()
        }
        
        students[roll_number] = student
        print(f"\n✓ Student {name} ({roll_number}) added successfully!")
        print(f"  Average: {average}% | Grade: {grade}")
        return True
        
    except ValueError as e:
        print(f"✗ Error: {e}")
        return False
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled.")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def search_student(students: Dict[str, Dict]) -> Optional[Dict]:
    """
    Search for a student by roll number.
    
    Args:
        students: Dictionary of students
        
    Returns:
        Student record if found, None otherwise
    """
    print("\n" + "="*50)
    print("SEARCH STUDENT")
    print("="*50)
    
    try:
        roll_number = input("Enter Roll Number to search: ").strip().upper()
        
        if roll_number in students:
            student = students[roll_number]
            display_student(student)
            return student
        else:
            print(f"✗ Student with roll number {roll_number} not found.")
            return None
            
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled.")
        return None
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

def search_by_name(students: Dict[str, Dict]) -> List[Dict]:
    """Search students by name (partial match)."""
    print("\n" + "="*50)
    print("SEARCH BY NAME")
    print("="*50)
    
    try:
        name_query = input("Enter name to search: ").strip().lower()
        if not name_query:
            print("✗ Name cannot be empty.")
            return []
        
        matches = [
            student for student in students.values()
            if name_query in student['name'].lower()
        ]
        
        if matches:
            print(f"\nFound {len(matches)} match(es):")
            for i, student in enumerate(matches, 1):
                print(f"  {i}. {student['roll_number']} - {student['name']} (Class: {student['class']})")
        else:
            print("No matches found.")
        
        return matches
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return []

def update_student(students: Dict[str, Dict]) -> bool:
    """
    Update an existing student record.
    
    Args:
        students: Dictionary of students
        
    Returns:
        True if updated successfully
    """
    print("\n" + "="*50)
    print("UPDATE STUDENT RECORD")
    print("="*50)
    
    try:
        roll_number = input("Enter Roll Number to update: ").strip().upper()
        
        if roll_number not in students:
            print(f"✗ Student with roll number {roll_number} not found.")
            return False
        
        student = students[roll_number]
        print(f"\nCurrent Record: {student['name']} ({roll_number})")
        print("-" * 40)
        
        # Update name
        new_name = input(f"Name [{student['name']}]: ").strip()
        if new_name and validate_name(new_name):
            student['name'] = new_name
        elif new_name:
            print("✗ Invalid name. Keeping original.")
        
        # Update age
        new_age = input(f"Age [{student['age']}]: ").strip()
        if new_age:
            try:
                age = int(new_age)
                if 10 <= age <= 30:
                    student['age'] = age
                else:
                    print("✗ Invalid age. Keeping original.")
            except ValueError:
                print("✗ Invalid age format. Keeping original.")
        
        # Update class
        new_class = input(f"Class [{student['class']}]: ").strip()
        if new_class:
            student['class'] = new_class
        
        # Update subjects/marks
        print("\nUpdate marks (press Enter to keep current, 'del' to remove subject):")
        for subject, marks in list(student['subjects'].items()):
            new_marks = input(f"  {subject} [{marks}]: ").strip()
            if new_marks.lower() == 'del':
                del student['subjects'][subject]
                print(f"  ✓ Removed {subject}")
            elif new_marks:
                try:
                    marks = float(new_marks)
                    if validate_marks(marks):
                        student['subjects'][subject] = marks
                    else:
                        print(f"  ✗ Invalid marks. Keeping original.")
                except ValueError:
                    print(f"  ✗ Invalid format. Keeping original.")
        
        # Add new subjects
        while True:
            new_subject = input("\n  Add new subject (or Enter to finish): ").strip()
            if not new_subject:
                break
            marks_input = input(f"  Marks for {new_subject} (0-100): ").strip()
            try:
                marks = float(marks_input)
                if validate_marks(marks):
                    student['subjects'][new_subject] = marks
                else:
                    print("  ✗ Invalid marks.")
            except ValueError:
                print("  ✗ Invalid format.")
        
        if not student['subjects']:
            print("✗ At least one subject is required. Update cancelled.")
            return False
        
        # Recalculate average and grade
        marks_list = list(student['subjects'].values())
        student['average'] = calculate_average(marks_list)
        student['grade'] = calculate_grade(student['average'])
        student['date_modified'] = datetime.now().isoformat()
        
        print(f"\n✓ Student {student['name']} ({roll_number}) updated successfully!")
        print(f"  New Average: {student['average']}% | New Grade: {student['grade']}")
        return True
        
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled.")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

def delete_student(students: Dict[str, Dict]) -> bool:
    """
    Delete a student record.
    
    Args:
        students: Dictionary of students
        
    Returns:
        True if deleted successfully
    """
    print("\n" + "="*50)
    print("DELETE STUDENT RECORD")
    print("="*50)
    
    try:
        roll_number = input("Enter Roll Number to delete: ").strip().upper()
        
        if roll_number not in students:
            print(f"✗ Student with roll number {roll_number} not found.")
            return False
        
        student = students[roll_number]
        print(f"\nStudent to delete: {student['name']} ({roll_number})")
        confirm = input("Are you sure? (yes/no): ").strip().lower()
        
        if confirm in ('yes', 'y'):
            del students[roll_number]
            print(f"✓ Student {student['name']} ({roll_number}) deleted successfully!")
            return True
        else:
            print("✗ Deletion cancelled.")
            return False
            
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled.")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

# =============================================================================
# DISPLAY AND REPORT FUNCTIONS
# =============================================================================

def display_student(student: Dict) -> None:
    """Display a single student's details."""
    print(f"\n{'='*50}")
    print(f"STUDENT DETAILS")
    print(f"{'='*50}")
    print(f"Roll Number : {student['roll_number']}")
    print(f"Name        : {student['name']}")
    print(f"Age         : {student['age']}")
    print(f"Class       : {student['class']}")
    print(f"Date Added  : {student.get('date_added', 'N/A')[:10]}")
    print(f"Last Modified: {student.get('date_modified', 'N/A')[:10]}")
    print(f"{'-'*50}")
    print(f"{'Subject':<20} {'Marks':>8}")
    print(f"{'-'*50}")
    for subject, marks in student['subjects'].items():
        print(f"{subject:<20} {marks:>8.1f}")
    print(f"{'-'*50}")
    print(f"{'Average':<20} {student['average']:>8.2f}%")
    print(f"{'Grade':<20} {student['grade']:>8}")
    print(f"{'Highest':<20} {calculate_highest(list(student['subjects'].values())):>8.1f}")
    print(f"{'Lowest':<20} {calculate_lowest(list(student['subjects'].values())):>8.1f}")
    print(f"{'='*50}")

def display_all_students(students: Dict[str, Dict]) -> None:
    """Display all students in a formatted table."""
    print("\n" + "="*80)
    print("ALL STUDENT RECORDS")
    print("="*80)
    
    if not students:
        print("No student records found.")
        return
    
    # Sort by roll number
    sorted_students = sorted(students.values(), key=lambda s: s['roll_number'])
    
    print(f"{'Roll No.':<12} {'Name':<25} {'Class':<10} {'Subjects':>8} {'Avg':>7} {'Grade':>6}")
    print("-"*80)
    
    for student in sorted_students:
        name = student['name'][:24] if len(student['name']) > 24 else student['name']
        print(f"{student['roll_number']:<12} {name:<25} {student['class']:<10} "
              f"{len(student['subjects']):>8} {student['average']:>7.2f}% {student['grade']:>6}")
    
    print("-"*80)
    print(f"Total Students: {len(students)}")

def generate_report_card(students: Dict[str, Dict]) -> bool:
    """Generate a detailed report card for a student."""
    print("\n" + "="*50)
    print("GENERATE REPORT CARD")
    print("="*50)
    
    try:
        roll_number = input("Enter Roll Number: ").strip().upper()
        
        if roll_number not in students:
            print(f"✗ Student with roll number {roll_number} not found.")
            return False
        
        student = students[roll_number]
        
        # Create report card
        report_card = {
            "roll_number": roll_number,
            "name": student['name'],
            "class": student['class'],
            "subjects": student['subjects'],
            "average": student['average'],
            "grade": student['grade'],
            "highest": calculate_highest(list(student['subjects'].values())),
            "lowest": calculate_lowest(list(student['subjects'].values())),
            "total_subjects": len(student['subjects']),
            "generated_on": datetime.now().isoformat()
        }
        
        # Save to report cards file
        if save_report_card(report_card):
            print("✓ Report card generated and saved!")
        
        # Display report card
        print(f"\n{'='*60}")
        print(f"REPORT CARD")
        print(f"{'='*60}")
        print(f"Student Name : {student['name']}")
        print(f"Roll Number  : {roll_number}")
        print(f"Class        : {student['class']}")
        print(f"Date         : {datetime.now().strftime('%Y-%m-%d')}")
        print(f"{'-'*60}")
        print(f"{'Subject':<25} {'Marks':>8} {'Status':>10}")
        print(f"{'-'*60}")
        
        for subject, marks in student['subjects'].items():
            status = "PASS" if marks >= 40 else "FAIL"
            print(f"{subject:<25} {marks:>8.1f} {status:>10}")
        
        print(f"{'-'*60}")
        print(f"{'Average':<25} {student['average']:>8.2f}%")
        print(f"{'Grade':<25} {student['grade']:>8}")
        print(f"{'Highest Marks':<25} {report_card['highest']:>8.1f}")
        print(f"{'Lowest Marks':<25} {report_card['lowest']:>8.1f}")
        print(f"{'Total Subjects':<25} {report_card['total_subjects']:>8}")
        print(f"{'='*60}")
        
        # Save to reports folder as text file
        ensure_directories()
        report_file = os.path.join(REPORTS_DIR, f"report_{roll_number}_{datetime.now().strftime('%Y%m%d')}.txt")
        with open(report_file, 'w') as f:
            f.write(f"REPORT CARD\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Student Name : {student['name']}\n")
            f.write(f"Roll Number  : {roll_number}\n")
            f.write(f"Class        : {student['class']}\n")
            f.write(f"{'-'*60}\n")
            for subject, marks in student['subjects'].items():
                status = "PASS" if marks >= 40 else "FAIL"
                f.write(f"{subject:<25} {marks:>8.1f} {status:>10}\n")
            f.write(f"{'-'*60}\n")
            f.write(f"Average: {student['average']:.2f}%\n")
            f.write(f"Grade: {student['grade']}\n")
            f.write(f"Highest: {report_card['highest']:.1f}\n")
            f.write(f"Lowest: {report_card['lowest']:.1f}\n")
        
        print(f"\n✓ Report card saved to: {report_file}")
        return True
        
    except Exception as e:
        print(f"✗ Error generating report: {e}")
        return False

def generate_class_report(students: Dict[str, Dict]) -> None:
    """Generate a class-wise performance report."""
    print("\n" + "="*50)
    print("CLASS PERFORMANCE REPORT")
    print("="*50)
    
    if not students:
        print("No student records found.")
        return
    
    # Group by class
    classes = {}
    for student in students.values():
        cls = student['class']
        if cls not in classes:
            classes[cls] = []
        classes[cls].append(student)
    
    for cls, class_students in sorted(classes.items()):
        print(f"\n{'='*60}")
        print(f"CLASS: {cls} ({len(class_students)} students)")
        print(f"{'='*60}")
        
        # Calculate class statistics
        all_averages = [s['average'] for s in class_students]
        class_avg = calculate_average(all_averages)
        highest_avg = max(all_averages)
        lowest_avg = min(all_averages)
        
        # Grade distribution
        grade_dist = {}
        for s in class_students:
            grade_dist[s['grade']] = grade_dist.get(s['grade'], 0) + 1
        
        print(f"Class Average: {class_avg:.2f}%")
        print(f"Highest Average: {highest_avg:.2f}%")
        print(f"Lowest Average: {lowest_avg:.2f}%")
        print(f"\nGrade Distribution:")
        for grade in ['A+', 'A', 'B+', 'B', 'C+', 'C', 'D', 'F']:
            if grade in grade_dist:
                print(f"  {grade}: {grade_dist[grade]} student(s)")
        
        # Top performers
        print(f"\nTop 3 Performers:")
        top_students = sorted(class_students, key=lambda s: s['average'], reverse=True)[:3]
        for i, student in enumerate(top_students, 1):
            print(f"  {i}. {student['name']} ({student['roll_number']}) - {student['average']:.2f}% ({student['grade']})")

def generate_subject_report(students: Dict[str, Dict]) -> None:
    """Generate subject-wise performance report."""
    print("\n" + "="*50)
    print("SUBJECT-WISE PERFORMANCE REPORT")
    print("="*50)
    
    if not students:
        print("No student records found.")
        return
    
    # Collect all subjects
    all_subjects = set()
    for student in students.values():
        all_subjects.update(student['subjects'].keys())
    
    for subject in sorted(all_subjects):
        marks = [s['subjects'][subject] for s in students.values() if subject in s['subjects']]
        if marks:
            avg = calculate_average(marks)
            highest = max(marks)
            lowest = min(marks)
            pass_count = sum(1 for m in marks if m >= 40)
            fail_count = len(marks) - pass_count
            
            print(f"\n{subject}:")
            print(f"  Students: {len(marks)} | Average: {avg:.2f}% | Highest: {highest:.1f} | Lowest: {lowest:.1f}")
            print(f"  Pass: {pass_count} | Fail: {fail_count}")

# =============================================================================
# MAIN MENU AND PROGRAM FLOW
# =============================================================================

def display_menu() -> None:
    """Display the main menu."""
    print("\n" + "="*60)
    print("STUDENT RECORD MANAGEMENT SYSTEM - VERSION 3")
    print("="*60)
    print("1.  Add New Student")
    print("2.  Search Student by Roll Number")
    print("3.  Search Students by Name")
    print("4.  Update Student Record")
    print("5.  Delete Student Record")
    print("6.  Display All Students")
    print("7.  Generate Student Report Card")
    print("8.  Generate Class Performance Report")
    print("9.  Generate Subject-wise Report")
    print("10. Save Data to File")
    print("11. Load Data from File")
    print("12. Exit")
    print("="*60)

def get_menu_choice() -> int:
    """Get and validate menu choice."""
    while True:
        try:
            choice = input("Enter your choice (1-12): ").strip()
            choice = int(choice)
            if 1 <= choice <= 12:
                return choice
            else:
                print("✗ Invalid choice. Please enter a number between 1 and 12.")
        except ValueError:
            print("✗ Invalid input. Please enter a number.")
        except KeyboardInterrupt:
            print("\n✗ Operation cancelled.")
            return 12

def main():
    """Main program loop."""
    print("Starting Student Record Management System...")
    
    # Load existing data
    students = load_data()
    
    while True:
        display_menu()
        choice = get_menu_choice()
        
        try:
            if choice == 1:
                add_student(students)
            elif choice == 2:
                search_student(students)
            elif choice == 3:
                search_by_name(students)
            elif choice == 4:
                update_student(students)
            elif choice == 5:
                delete_student(students)
            elif choice == 6:
                display_all_students(students)
            elif choice == 7:
                generate_report_card(students)
            elif choice == 8:
                generate_class_report(students)
            elif choice == 9:
                generate_subject_report(students)
            elif choice == 10:
                save_data(students)
            elif choice == 11:
                students = load_data()
            elif choice == 12:
                # Auto-save on exit
                print("\nSaving data before exit...")
                save_data(students)
                print("Thank you for using Student Record Management System!")
                break
        except Exception as e:
            print(f"✗ An unexpected error occurred: {e}")
            print("The system will continue running.")

if __name__ == "__main__":
    main()