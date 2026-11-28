# File Structure Documentation
## Student Record and Academic Management System - Version 3

---

### 1. Project Directory Structure

```
Student_Record_Management_System/
│
├── source_code/
│   ├── student_record_system.py      # Main application (single-file modular design)
│   └── test_student_system.py        # Unit test suite
│
├── student_data/
│   ├── students.json                 # Primary student records (JSON)
│   └── report_cards.json             # Generated report cards archive (JSON)
│
├── reports/
│   ├── report_STU001_20241128.txt    # Individual report cards (text)
│   ├── report_STU002_20241128.txt
│   └── ...
│
├── documentation/
│   ├── Functional_Design_Document.md      # System functional specification
│   ├── Algorithm_Design_Report.md         # Algorithm descriptions & complexity
│   ├── Pseudocode_Document.md             # Detailed pseudocode for all functions
│   ├── Function_Documentation.md          # API documentation for all functions
│   ├── File_Structure.md                  # This file
│   ├── Test_Cases.md                      # Test case specifications
│   ├── Exception_Handling_Report.md       # Exception handling documentation
│   └── README.md                          # Project overview & usage guide
│
├── screenshots/
│   ├── menu_screenshot.png             # Main menu display
│   ├── add_student_screenshot.png      # Add student workflow
│   ├── search_student_screenshot.png   # Search functionality
│   ├── report_card_screenshot.png      # Generated report card
│   └── class_report_screenshot.png     # Class performance report
│
└── README.md                           # Root project README
```

---

### 2. File Descriptions

#### 2.1 Source Code Files

| File | Description | Lines | Modules |
|------|-------------|-------|---------|
| `source_code/student_record_system.py` | Main application with all modules integrated | ~600+ | Validation, Grade Calculation, File Handling, Student Management, Report Generation, Main Program |
| `source_code/test_student_system.py` | Comprehensive test suite | ~400+ | Unit Tests, Integration Tests, Boundary Tests, Exception Tests |

#### 2.2 Data Files

| File | Format | Description | Schema |
|------|--------|-------------|--------|
| `student_data/students.json` | JSON | Primary persistent storage for student records | See Section 3.1 |
| `student_data/report_cards.json` | JSON | Archive of all generated report cards | See Section 3.2 |

#### 2.3 Report Files

| File Pattern | Format | Description |
|--------------|--------|-------------|
| `reports/report_{ROLL}_{YYYYMMDD}.txt` | Text | Formatted individual report card for printing/sharing |

#### 2.4 Documentation Files

| File | Purpose |
|------|---------|
| `Functional_Design_Document.md` | System requirements, architecture, data model, UI design |
| `Algorithm_Design_Report.md` | Algorithms with complexity analysis |
| `Pseudocode_Document.md` | Detailed pseudocode for all functions |
| `Function_Documentation.md` | API reference for all functions |
| `File_Structure.md` | This document - project organization |
| `Test_Cases.md` | Test case specifications and results |
| `Exception_Handling_Report.md` | Exception handling strategies |
| `README.md` | Project overview, installation, usage |

---

### 3. Data File Schemas

#### 3.1 students.json

**Structure:** JSON Object (Dictionary)
**Key:** Roll Number (String)
**Value:** Student Record Object

```json
{
  "STU001": {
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
    "date_added": "2024-01-15T10:30:00.123456",
    "date_modified": "2024-01-20T14:45:00.789012"
  },
  "STU002": {
    "roll_number": "STU002",
    "name": "Jane Smith",
    "age": 18,
    "class": "12B",
    "subjects": {
      "Mathematics": 92.0,
      "English": 88.0,
      "Biology": 95.0
    },
    "average": 91.67,
    "grade": "A+",
    "date_added": "2024-01-16T09:15:00.000000",
    "date_modified": "2024-01-20T14:45:00.789012"
  }
}
```

**Field Descriptions:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| roll_number | String | Yes | Unique identifier (PK) |
| name | String | Yes | Student full name |
| age | Integer | Yes | Age (10-30) |
| class | String | Yes | Class/Grade identifier |
| subjects | Object | Yes | Subject → Marks mapping |
| average | Number | Yes | Calculated average (2 decimals) |
| grade | String | Yes | Letter grade (A+ to F) |
| date_added | String | Yes | ISO 8601 timestamp |
| date_modified | String | Yes | ISO 8601 timestamp |

---

#### 3.2 report_cards.json

**Structure:** JSON Array of Report Card Objects

```json
[
  {
    "roll_number": "STU001",
    "name": "John Doe",
    "class": "10A",
    "subjects": {
      "Mathematics": 85.0,
      "Physics": 90.0,
      "Chemistry": 78.5
    },
    "average": 84.5,
    "grade": "A",
    "highest": 90.0,
    "lowest": 78.5,
    "total_subjects": 3,
    "generated_on": "2024-01-20T15:00:00.123456"
  },
  {
    "roll_number": "STU002",
    "name": "Jane Smith",
    "class": "12B",
    "subjects": {
      "Mathematics": 92.0,
      "English": 88.0,
      "Biology": 95.0
    },
    "average": 91.67,
    "grade": "A+",
    "highest": 95.0,
    "lowest": 88.0,
    "total_subjects": 3,
    "generated_on": "2024-01-20T15:05:00.789012"
  }
]
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| roll_number | String | Student roll number |
| name | String | Student name |
| class | String | Student class |
| subjects | Object | Subject → Marks |
| average | Number | Average percentage |
| grade | String | Letter grade |
| highest | Number | Highest subject marks |
| lowest | Number | Lowest subject marks |
| total_subjects | Integer | Number of subjects |
| generated_on | String | ISO 8601 timestamp |

---

#### 3.3 Report Text File Format

**File:** `reports/report_STU001_20241128.txt`

```
REPORT CARD
Generated: 2024-11-28 15:00:00
Student Name : John Doe
Roll Number  : STU001
Class        : 10A
------------------------------------------------------------
Subject                      Marks     Status
------------------------------------------------------------
Mathematics                   85.0      PASS
Physics                       90.0      PASS
Chemistry                     78.5      PASS
------------------------------------------------------------
Average: 84.50%
Grade: A
Highest: 90.0
Lowest: 78.5
```

---

### 4. Module Organization (Logical)

Although implemented in a single Python file for simplicity, the code is organized into logical modules:

```
student_record_system.py
│
├── CONSTANTS & CONFIGURATION
│   ├── DATA_DIR, REPORTS_DIR
│   ├── STUDENTS_FILE, REPORT_CARDS_FILE
│   └── GRADE_BOUNDARIES
│
├── UTILITY FUNCTIONS
│   ├── ensure_directories()
│   ├── validate_marks()
│   ├── validate_roll_number()
│   └── validate_name()
│
├── FILE HANDLING MODULE
│   ├── save_data()
│   ├── load_data()
│   ├── save_report_card()
│   └── load_report_cards()
│
├── GRADE CALCULATION MODULE
│   ├── calculate_grade()
│   ├── calculate_average()
│   ├── calculate_highest()
│   └── calculate_lowest()
│
├── STUDENT MANAGEMENT MODULE
│   ├── add_student()
│   ├── search_student()
│   ├── search_by_name()
│   ├── update_student()
│   ├── delete_student()
│   ├── display_student()
│   └── display_all_students()
│
├── REPORT GENERATION MODULE
│   ├── generate_report_card()
│   ├── generate_class_report()
│   └── generate_subject_report()
│
└── MAIN PROGRAM
    ├── display_menu()
    ├── get_menu_choice()
    └── main()
```

---

### 5. Directory Creation Logic

The system automatically creates required directories on first run:

```python
def ensure_directories():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)
```

**Called by:** `save_data()`, `save_report_card()`, `generate_report_card()`

**Directories created relative to project root:**
- `student_data/` - JSON data files
- `reports/` - Generated text reports

---

### 6. File Paths (Runtime)

| Constant | Value | Purpose |
|----------|-------|---------|
| `DATA_DIR` | `../student_data` | Data files directory |
| `REPORTS_DIR` | `../reports` | Report output directory |
| `STUDENTS_FILE` | `../student_data/students.json` | Main data file |
| `REPORT_CARDS_FILE` | `../student_data/report_cards.json` | Report archive |

**Resolution:** Paths are resolved relative to the source code file location using `os.path.dirname(__file__)`

---

### 7. Backup & Recovery

#### 7.1 Automatic Backup Strategy

- **On Load:** If `students.json` is corrupted, system starts fresh (no automatic backup)
- **On Save:** Overwrites existing file (consider implementing backup rotation for production)

#### 7.2 Manual Backup Commands

```bash
# Backup data
cp student_data/students.json student_data/students_backup_$(date +%Y%m%d).json

# Restore data
cp student_data/students_backup_20241128.json student_data/students.json
```

---

### 8. File Permissions (Recommended)

| File/Directory | Permissions | Owner |
|----------------|-------------|-------|
| `source_code/` | 755 (rwxr-xr-x) | Developer |
| `student_data/` | 755 (rwxr-xr-x) | Application |
| `student_data/*.json` | 644 (rw-r--r--) | Application |
| `reports/` | 755 (rwxr-xr-x) | Application |
| `reports/*.txt` | 644 (rw-r--r--) | Application |
| `documentation/` | 755 (rwxr-xr-x) | Developer |
| `documentation/*.md` | 644 (rw-r--r--) | Developer |

---

### 9. Version Control (Git)

**Recommended `.gitignore`:**

```gitignore
# Data files (regenerated)
student_data/*.json
reports/*.txt

# Python cache
__pycache__/
*.pyc

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db
```

**Files to Track:**
- `source_code/*.py`
- `documentation/*.md`
- `README.md`
- `requirements.txt` (if dependencies added)

---

*Document Version: 1.0*  
*Last Updated: November 2026*