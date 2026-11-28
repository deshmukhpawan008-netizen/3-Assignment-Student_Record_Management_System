# Functional Design Document
## Student Record and Academic Management System - Version 3

---

### 1. Project Overview

**Project Title:** Student Record and Academic Management System – Modular Programming and Persistent Data Management

**Version:** 3.0

**Objective:** Transform the Student Record Management System into a modular application capable of storing student records permanently and handling user errors gracefully.

**Development Methodology:** Complete Software Engineering Workflow
- Problem Understanding → Algorithm Design → Flowchart → Pseudocode → Modular Design → Python Implementation → Testing → Documentation

---

### 2. System Scope

#### 2.1 Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-01 | Add new student records with validation | High |
| FR-02 | Search students by roll number | High |
| FR-03 | Search students by name (partial match) | High |
| FR-04 | Update existing student records | High |
| FR-05 | Delete student records with confirmation | High |
| FR-06 | Calculate average marks using built-in functions | High |
| FR-07 | Calculate grades based on average marks | High |
| FR-08 | Generate individual student report cards | High |
| FR-09 | Generate class-wise performance reports | Medium |
| FR-10 | Generate subject-wise performance reports | Medium |
| FR-11 | Save student data to persistent storage (JSON) | High |
| FR-12 | Load student data from persistent storage | High |
| FR-13 | Handle invalid marks input (0-100 range) | High |
| FR-14 | Handle missing student records | High |
| FR-15 | Handle incorrect roll numbers | High |
| FR-16 | Handle missing/corrupted data files | High |
| FR-17 | Handle invalid menu choices | High |
| FR-18 | Organize project into modular folders | Medium |

#### 2.2 Non-Functional Requirements

| ID | Requirement | Specification |
|----|-------------|---------------|
| NFR-01 | Data Persistence | JSON file storage with UTF-8 encoding |
| NFR-02 | Error Handling | Graceful degradation, no crashes |
| NFR-03 | Input Validation | Server-side validation for all inputs |
| NFR-04 | Modularity | Functions < 50 lines, single responsibility |
| NFR-05 | Documentation | Docstrings for all functions |
| NFR-06 | Testing | Unit, integration, boundary, exception tests |
| NFR-07 | Performance | O(1) lookup by roll number, O(n) for searches |

---

### 3. System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    MAIN APPLICATION                          │
├─────────────────────────────────────────────────────────────┤
│  Menu System → Function Dispatcher → Core Modules           │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  STUDENT      │    │  GRADE        │    │  FILE         │
│  MANAGEMENT   │    │  CALCULATION  │    │  HANDLING     │
│  MODULE       │    │  MODULE       │    │  MODULE       │
├───────────────┤    ├───────────────┤    ├───────────────┤
│ add_student() │    │calculate_grade│    │ save_data()   │
│search_student│    │calculate_avg  │    │ load_data()   │
│update_student│    │calculate_high │    │ save_report() │
│delete_student│    │calculate_low  │    │ load_reports()│
└───────────────┘    └───────────────┘    └───────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              ▼
                   ┌─────────────────────┐
                   │  REPORT GENERATION  │
                   │  MODULE             │
                   ├─────────────────────┤
                   │generate_report_card│
                   │generate_class_rep  │
                   │generate_subject_rep│
                   └─────────────────────┘
                              │
                              ▼
                   ┌─────────────────────┐
                   │  DATA STORAGE       │
                   │  (JSON Files)       │
                   ├─────────────────────┤
                   │ students.json       │
                   │ report_cards.json   │
                   └─────────────────────┘
```

---

### 4. Data Model

#### 4.1 Student Record Structure

```json
{
  "roll_number": "STU001",
  "name": "John Doe",
  "age": 20,
  "class": "10A",
  "subjects": {
    "Mathematics": 85.0,
    "Physics": 90.0,
    "Chemistry": 78.5
  },
  "average": 84.5,
  "grade": "A",
  "date_added": "2024-01-15T10:30:00",
  "date_modified": "2024-01-20T14:45:00"
}
```

#### 4.2 Report Card Structure

```json
{
  "roll_number": "STU001",
  "name": "John Doe",
  "class": "10A",
  "subjects": {"Mathematics": 85.0, "Physics": 90.0, "Chemistry": 78.5},
  "average": 84.5,
  "grade": "A",
  "highest": 90.0,
  "lowest": 78.5,
  "total_subjects": 3,
  "generated_on": "2024-01-20T15:00:00"
}
```

#### 4.3 Grade Boundaries

| Grade | Minimum Marks |
|-------|---------------|
| A+    | 90            |
| A     | 80            |
| B+    | 70            |
| B     | 60            |
| C+    | 50            |
| C     | 40            |
| D     | 30            |
| F     | 0             |

---

### 5. Module Specifications

#### 5.1 Student Management Module (`student_management.py`)

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `add_student(students)` | Add new student with validation | `students: Dict` | `bool` |
| `search_student(students)` | Search by roll number | `students: Dict` | `Dict/None` |
| `search_by_name(students)` | Partial name search | `students: Dict` | `List[Dict]` |
| `update_student(students)` | Update existing record | `students: Dict` | `bool` |
| `delete_student(students)` | Delete with confirmation | `students: Dict` | `bool` |
| `display_student(student)` | Format student display | `student: Dict` | `None` |
| `display_all_students(students)` | Table view of all students | `students: Dict` | `None` |

#### 5.2 Grade Calculation Module (`grade_calculation.py`)

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `calculate_grade(average)` | Determine letter grade | `average: float` | `str` |
| `calculate_average(marks)` | Mean using `sum()` | `marks: List[float]` | `float` |
| `calculate_highest(marks)` | Max using `max()` | `marks: List[float]` | `float` |
| `calculate_lowest(marks)` | Min using `min()` | `marks: List[float]` | `float` |

#### 5.3 File Handling Module (`file_handling.py`)

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `save_data(students)` | Persist to JSON | `students: Dict` | `bool` |
| `load_data()` | Load from JSON | - | `Dict` |
| `save_report_card(report)` | Save report card | `report: Dict` | `bool` |
| `load_report_cards()` | Load all reports | - | `List[Dict]` |
| `ensure_directories()` | Create folders | - | `None` |

#### 5.4 Report Generation Module (`report_generation.py`)

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `generate_report_card(students)` | Individual report | `students: Dict` | `bool` |
| `generate_class_report(students)` | Class performance | `students: Dict` | `None` |
| `generate_subject_report(students)` | Subject analysis | `students: Dict` | `None` |

#### 5.5 Validation Module (`validation.py`)

| Function | Description | Parameters | Returns |
|----------|-------------|------------|---------|
| `validate_marks(marks)` | Range 0-100 | `marks: float` | `bool` |
| `validate_roll_number(roll)` | Alphanumeric 4-10 | `roll: str` | `bool` |
| `validate_name(name)` | Non-empty, ≤50 chars | `name: str` | `bool` |

---

### 6. User Interface Design

#### 6.1 Main Menu

```
============================================================
STUDENT RECORD MANAGEMENT SYSTEM - VERSION 3
============================================================
1.  Add New Student
2.  Search Student by Roll Number
3.  Search Students by Name
4.  Update Student Record
5.  Delete Student Record
6.  Display All Students
7.  Generate Student Report Card
8.  Generate Class Performance Report
9.  Generate Subject-wise Report
10. Save Data to File
11. Load Data from File
12. Exit
============================================================
```

#### 6.2 Input Validation Messages

| Scenario | Message |
|----------|---------|
| Invalid marks | "Invalid marks. Must be a number between 0 and 100." |
| Duplicate roll number | "Student with roll number X already exists." |
| Student not found | "Student with roll number X not found." |
| Invalid roll number format | "Invalid roll number. Must be 4-10 alphanumeric characters." |
| Invalid menu choice | "Invalid choice. Please enter a number between 1 and 12." |
| File permission error | "Permission denied. Cannot write/read to file." |
| Corrupted data file | "Corrupted data file. Starting with empty records." |

---

### 7. Error Handling Strategy

#### 7.1 Exception Types Handled

| Exception Type | Context | Handling |
|----------------|---------|----------|
| `ValueError` | Invalid numeric input | Display message, retry |
| `KeyError` | Missing student record | Display "not found" message |
| `PermissionError` | File access denied | Display error, continue |
| `json.JSONDecodeError` | Corrupted data file | Reset to empty, log warning |
| `KeyboardInterrupt` | User cancels (Ctrl+C) | Clean exit, auto-save |
| `FileNotFoundError` | Missing data file | Start fresh, inform user |
| `TypeError` | Invalid function arguments | Log error, use defaults |

#### 7.2 Recovery Strategies

1. **Input Errors**: Prompt user to re-enter valid data
2. **File Errors**: Continue with in-memory data, warn user
3. **Data Corruption**: Backup corrupted file, start fresh
4. **System Errors**: Log error, maintain application stability

---

### 8. Security Considerations

- No sensitive data encryption required (educational system)
- Input sanitization for all user inputs
- File permissions respected (read/write checks)
- No SQL injection risk (JSON file storage)
- Roll number validation prevents injection attacks

---

### 9. Performance Requirements

| Operation | Expected Time | Complexity |
|-----------|---------------|------------|
| Add Student | < 100ms | O(1) |
| Search by Roll | < 10ms | O(1) |
| Search by Name | < 50ms | O(n) |
| Update Student | < 100ms | O(1) |
| Delete Student | < 50ms | O(1) |
| Save Data | < 500ms | O(n) |
| Load Data | < 500ms | O(n) |
| Generate Report | < 200ms | O(n) |

---

### 10. Future Enhancements

1. **Database Integration**: Migrate from JSON to SQLite/PostgreSQL
2. **Web Interface**: Flask/Django web frontend
3. **Authentication**: User login with roles (admin, teacher, student)
4. **Attendance Tracking**: Separate attendance module
5. **Export Formats**: PDF, Excel, CSV export for reports
6. **Email Notifications**: Automated report card emails
7. **Batch Operations**: Import/export via CSV
8. **Audit Trail**: Track all modifications with timestamps

---

### 11. Approval

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Developer | | | |
| Reviewer | | | |
| Approver | | | |

---

*Document Version: 1.0*  
*Last Updated: November 2026*