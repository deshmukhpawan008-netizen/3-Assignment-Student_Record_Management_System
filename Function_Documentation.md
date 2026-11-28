# Function Documentation
## Student Record and Academic Management System - Version 3

---

### 1. Module: Validation Functions

#### `validate_marks(marks: float) -> bool`
**Purpose:** Validates that marks are within the acceptable range (0-100).

**Parameters:**
- `marks` (float): The marks value to validate

**Returns:** `bool` - True if valid (0 ≤ marks ≤ 100), False otherwise

**Examples:**
```python
validate_marks(85)      # True
validate_marks(0)       # True
validate_marks(100)     # True
validate_marks(-1)      # False
validate_marks(101)     # False
```

**Used By:** `add_student()`, `update_student()`

---

#### `validate_roll_number(roll_number: str) -> bool`
**Purpose:** Validates roll number format (alphanumeric, 4-10 characters).

**Parameters:**
- `roll_number` (str): The roll number to validate

**Returns:** `bool` - True if valid format, False otherwise

**Validation Rules:**
- Must be alphanumeric (letters and numbers only)
- Length between 4 and 10 characters inclusive
- Case insensitive (converted to uppercase)

**Examples:**
```python
validate_roll_number("STU1")      # True
validate_roll_number("ABC123")    # True
validate_roll_number("STU")       # False (too short)
validate_roll_number("STU@1")     # False (special char)
validate_roll_number("A"*11)      # False (too long)
```

**Used By:** `add_student()`, `search_student()`, `update_student()`, `delete_student()`

---

#### `validate_name(name: str) -> bool`
**Purpose:** Validates student name (non-empty, max 50 chars after trimming).

**Parameters:**
- `name` (str): The name to validate

**Returns:** `bool` - True if valid, False otherwise

**Validation Rules:**
- After trimming whitespace, length must be 1-50 characters
- Allows spaces and special characters in name

**Examples:**
```python
validate_name("John Doe")         # True
validate_name("  Jane  ")         # True
validate_name("")                 # False
validate_name("A"*51)             # False
```

**Used By:** `add_student()`, `update_student()`

---

### 2. Module: Grade Calculation Functions

#### `calculate_grade(average_marks: float) -> str`
**Purpose:** Determines letter grade based on average marks using predefined boundaries.

**Parameters:**
- `average_marks` (float): Average percentage (0-100)

**Returns:** `str` - Letter grade (A+, A, B+, B, C+, C, D, F)

**Grade Boundaries:**
| Grade | Minimum Average |
|-------|-----------------|
| A+    | 90              |
| A     | 80              |
| B+    | 70              |
| B     | 60              |
| C+    | 50              |
| C     | 40              |
| D     | 30              |
| F     | 0               |

**Algorithm:** Iterates through boundaries in descending order, returns first matching grade.

**Examples:**
```python
calculate_grade(95)   # "A+"
calculate_grade(85)   # "A"
calculate_grade(72)   # "B+"
calculate_grade(40)   # "C"
calculate_grade(25)   # "F"
```

**Used By:** `add_student()`, `update_student()`, `generate_report_card()`

---

#### `calculate_average(marks: List[float]) -> float`
**Purpose:** Calculates arithmetic mean of marks using built-in `sum()` and `len()`.

**Parameters:**
- `marks` (List[float]): List of subject marks

**Returns:** `float` - Average rounded to 2 decimal places, or 0.0 if empty

**Implementation:**
```python
def calculate_average(marks):
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)
```

**Examples:**
```python
calculate_average([80, 90, 100])    # 90.0
calculate_average([50, 60, 70])     # 60.0
calculate_average([33.5, 66.5])     # 50.0
calculate_average([])               # 0.0
```

**Built-in Functions Used:** `sum()`, `len()`, `round()`

**Used By:** `add_student()`, `update_student()`, `generate_class_report()`

---

#### `calculate_highest(marks: List[float]) -> float`
**Purpose:** Returns the maximum value from marks list using built-in `max()`.

**Parameters:**
- `marks` (List[float]): List of subject marks

**Returns:** `float` - Highest mark, or 0.0 if empty

**Examples:**
```python
calculate_highest([80, 90, 70, 85])  # 90.0
calculate_highest([50])               # 50.0
calculate_highest([])                 # 0.0
```

**Built-in Functions Used:** `max()`

**Used By:** `generate_report_card()`, `display_student()`

---

#### `calculate_lowest(marks: List[float]) -> float`
**Purpose:** Returns the minimum value from marks list using built-in `min()`.

**Parameters:**
- `marks` (List[float]): List of subject marks

**Returns:** `float` - Lowest mark, or 0.0 if empty

**Examples:**
```python
calculate_lowest([80, 90, 70, 85])   # 70.0
calculate_lowest([50])                # 50.0
calculate_lowest([])                  # 0.0
```

**Built-in Functions Used:** `min()`

**Used By:** `generate_report_card()`, `display_student()`

---

### 3. Module: File Handling Functions

#### `ensure_directories() -> None`
**Purpose:** Creates required directories if they don't exist.

**Directories Created:**
- `student_data/` - For JSON data files
- `reports/` - For generated report text files

**Implementation:** Uses `os.makedirs(..., exist_ok=True)`

**Called By:** `save_data()`, `save_report_card()`, `generate_report_card()`

---

#### `save_data(students: Dict[str, Dict]) -> bool`
**Purpose:** Persists student records to JSON file.

**Parameters:**
- `students` (Dict): Dictionary mapping roll_number to student record

**Returns:** `bool` - True on success, False on failure

**File Format:** JSON with indentation (4 spaces), ISO format timestamps

**Error Handling:**
- `PermissionError`: Cannot write to file
- Generic `Exception`: Any other I/O error

**Side Effects:** Prints status message to console

**Used By:** Main menu option 10, auto-save on exit

---

#### `load_data() -> Dict[str, Dict]`
**Purpose:** Loads student records from JSON file.

**Returns:** `Dict` - Student records dictionary, empty dict if file missing/corrupted

**Error Handling:**
- `FileNotFoundError`: No data file exists (returns empty dict)
- `json.JSONDecodeError`: Corrupted file (returns empty dict)
- `PermissionError`: Cannot read file (returns empty dict)
- Generic `Exception`: Any other error (returns empty dict)

**Side Effects:** Prints load status and record count

**Used By:** Main menu option 11, program initialization

---

#### `save_report_card(report_card: Dict) -> bool`
**Purpose:** Appends a report card to the report cards JSON file.

**Parameters:**
- `report_card` (Dict): Report card data structure

**Returns:** `bool` - True on success

**File:** `student_data/report_cards.json` (JSON array)

**Used By:** `generate_report_card()`

---

#### `load_report_cards() -> List[Dict]`
**Purpose:** Loads all saved report cards.

**Returns:** `List[Dict]` - List of report card objects, empty list if none

**Used By:** `save_report_card()` (to read existing before appending)

---

### 4. Module: Student Management Functions

#### `add_student(students: Dict[str, Dict]) -> bool`
**Purpose:** Interactive function to add a new student record with full validation.

**Parameters:**
- `students` (Dict): Mutable dictionary to add the new student to

**Returns:** `bool` - True if added successfully

**Workflow:**
1. Prompt and validate roll number (unique, format)
2. Prompt and validate name
3. Prompt and validate age (10-30)
4. Prompt for class/grade
5. Prompt for subjects and marks (loop until empty)
6. Validate at least one subject
7. Calculate average and grade
8. Create record with timestamps
9. Add to dictionary

**Error Handling:**
- `ValueError`: Invalid input format
- `KeyboardInterrupt`: User cancellation
- Generic `Exception`: Unexpected errors

**Side Effects:** Modifies `students` dictionary in-place, prints status

---

#### `search_student(students: Dict[str, Dict]) -> Optional[Dict]`
**Purpose:** Search for a student by roll number and display details.

**Parameters:**
- `students` (Dict): Student records dictionary

**Returns:** `Dict` or `None` - Student record if found

**Workflow:**
1. Prompt for roll number (uppercase, trimmed)
2. Dictionary lookup O(1)
3. If found: display full details, return record
4. If not found: print message, return None

**Error Handling:** `KeyboardInterrupt`, generic exceptions

---

#### `search_by_name(students: Dict[str, Dict]) -> List[Dict]`
**Purpose:** Partial name search across all students.

**Parameters:**
- `students` (Dict): Student records dictionary

**Returns:** `List[Dict]` - List of matching students

**Algorithm:** Case-insensitive substring match on student names

**Complexity:** O(n × m) where n=students, m=avg name length

**Side Effects:** Prints match count and list

---

#### `update_student(students: Dict[str, Dict]) -> bool`
**Purpose:** Interactive update of an existing student record.

**Parameters:**
- `students` (Dict): Student records dictionary

**Returns:** `bool` - True if updated successfully

**Workflow:**
1. Prompt for roll number, verify exists
2. Display current record
3. Prompt for each field (name, age, class) with current value as default
4. Validate new values if provided
5. Update subjects: modify marks, delete subjects ("del"), add new
6. Validate at least one subject remains
7. Recalculate average and grade
8. Update modification timestamp

**Error Handling:** `KeyboardInterrupt`, `ValueError`, generic exceptions

**Side Effects:** Modifies student record in-place

---

#### `delete_student(students: Dict[str, Dict]) -> bool`
**Purpose:** Delete a student record with confirmation.

**Parameters:**
- `students` (Dict): Student records dictionary

**Returns:** `bool` - True if deleted

**Workflow:**
1. Prompt for roll number
2. Verify exists, display student name
3. Confirm deletion (yes/y)
4. Delete from dictionary if confirmed

**Error Handling:** `KeyboardInterrupt`, generic exceptions

---

#### `display_student(student: Dict) -> None`
**Purpose:** Format and display a single student's complete details.

**Parameters:**
- `student` (Dict): Student record to display

**Output Format:**
```
============================================================
STUDENT DETAILS
============================================================
Roll Number : STU001
Name        : John Doe
Age         : 20
Class       : 10A
Date Added  : 2024-01-15
Last Modified: 2024-01-20
------------------------------------------------------------
Subject                 Marks
------------------------------------------------------------
Mathematics                85.0
Physics                    90.0
Chemistry                  78.5
------------------------------------------------------------
Average                   84.50%
Grade                         A
Highest                     90.0
Lowest                      78.5
============================================================
```

---

#### `display_all_students(students: Dict[str, Dict]) -> None`
**Purpose:** Display all students in a formatted table.

**Parameters:**
- `students` (Dict): Student records dictionary

**Output Format:** Sorted by roll number, tabular display

**Built-in Functions Used:** `sorted()` with lambda key

**Complexity:** O(n log n) due to sorting

---

### 5. Module: Report Generation Functions

#### `generate_report_card(students: Dict[str, Dict]) -> bool`
**Purpose:** Generate and save a detailed report card for a student.

**Parameters:**
- `students` (Dict): Student records dictionary

**Returns:** `bool` - True if generated successfully

**Workflow:**
1. Prompt for roll number
2. Verify student exists
3. Calculate statistics (highest, lowest, subject count)
4. Create report card object
5. Save to `report_cards.json`
6. Display formatted report card
7. Save text file to `reports/` folder

**Output Files:**
- `student_data/report_cards.json` (JSON array)
- `reports/report_{ROLL}_{YYYYMMDD}.txt` (formatted text)

---

#### `generate_class_report(students: Dict[str, Dict]) -> None`
**Purpose:** Generate class-wise performance analysis report.

**Parameters:**
- `students` (Dict): Student records dictionary

**Analysis Performed:**
- Group students by class
- Class average, highest, lowest
- Grade distribution per class
- Top 3 performers per class

**Built-in Functions Used:** `sorted()`, `enumerate()`, `max()`, `min()`

---

#### `generate_subject_report(students: Dict[str, Dict]) -> None`
**Purpose:** Generate subject-wise performance analysis.

**Parameters:**
- `students` (Dict): Student records dictionary

**Analysis Performed:**
- Collect all unique subjects across students
- For each subject: average, highest, lowest, pass/fail count
- Pass threshold: 40 marks

**Complexity:** O(n × s) where n=students, s=subjects

---

### 6. Module: Main Program Functions

#### `display_menu() -> None`
**Purpose:** Display the main menu options.

**Output:** Formatted menu with 12 options

---

#### `get_menu_choice() -> int`
**Purpose:** Get and validate user menu selection.

**Returns:** `int` - Valid choice (1-12)

**Validation Loop:**
- Prompt for input
- Convert to integer
- Check range 1-12
- Repeat on invalid input
- Handle `KeyboardInterrupt` (returns 12/exit)

---

#### `main() -> None`
**Purpose:** Main program entry point and event loop.

**Workflow:**
1. Load existing data on startup
2. Display menu
3. Get user choice
4. Dispatch to appropriate function
5. Handle exceptions gracefully
6. Auto-save on exit (choice 12)

**Exception Handling:** Catches all exceptions in main loop, prints error, continues

---

### 7. Built-in Functions Usage Summary

| Built-in Function | Used In | Purpose |
|-------------------|---------|---------|
| `sum()` | `calculate_average()` | Sum marks for average |
| `len()` | `calculate_average()`, `display_all_students()` | Count elements |
| `max()` | `calculate_highest()`, `generate_class_report()` | Find maximum |
| `min()` | `calculate_lowest()`, `generate_class_report()` | Find minimum |
| `sorted()` | `display_all_students()`, `generate_class_report()` | Sort records |
| `enumerate()` | `display_all_students()`, `generate_class_report()` | Indexed iteration |
| `zip()` | Available for parallel iteration | Combine iterables |
| `round()` | `calculate_average()` | 2 decimal precision |
| `isalnum()` | `validate_roll_number()` | Alphanumeric check |
| `upper()`, `lower()`, `strip()` | All input functions | String normalization |
| `json.dump/load` | File handling | JSON serialization |
| `datetime.isoformat()` | Timestamps | Standardized dates |
| `os.makedirs()` | `ensure_directories()` | Create directories |
| `os.path.exists()` | File operations | Check file existence |

---

*Document Version: 1.0*  
*Last Updated: November 2026*