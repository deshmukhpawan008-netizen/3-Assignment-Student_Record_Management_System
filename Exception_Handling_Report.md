# Exception Handling Report
## Student Record and Academic Management System - Version 3

---

### 1. Exception Handling Philosophy

The system follows a **defensive programming** approach with **graceful degradation** as the core principle:

> **"The application must never crash due to user input or environmental errors. All exceptions are caught, logged, and the system continues operating."**

#### Design Principles:
1. **Catch Specific Exceptions First** - Handle known error types explicitly
2. **Catch Generic Exceptions Last** - Safety net for unexpected errors
3. **Inform the User** - Clear, actionable error messages
4. **Preserve State** - Never lose in-memory data due to I/O errors
5. **Log for Debugging** - Print exception details for troubleshooting
6. **Continue Operation** - Return to main menu after any error

---

### 2. Exception Taxonomy

#### 2.1 Input Validation Exceptions

| Exception | Source | Handling Strategy |
|-----------|--------|-------------------|
| `ValueError` | `int()`, `float()` conversion | Display "Invalid format" message, retry/input loop continues |
| `ValueError` | Custom validation (age, marks) | Display specific constraint message, retry |
| `KeyboardInterrupt` | User presses Ctrl+C | Clean exit from current operation, return to menu |

#### 2.2 Data Access Exceptions

| Exception | Source | Handling Strategy |
|-----------|--------|-------------------|
| `FileNotFoundError` | `load_data()` - missing file | Return empty dict, inform user "Starting fresh" |
| `PermissionError` | File read/write | Display "Permission denied", return failure, continue |
| `json.JSONDecodeError` | Corrupted JSON file | Return empty dict, warn "Corrupted file, starting fresh" |
| `OSError` | Other I/O errors | Generic handler, display error, continue |

#### 2.3 Runtime Exceptions

| Exception | Source | Handling Strategy |
|-----------|--------|-------------------|
| `KeyError` | Dictionary access (student not found) | Checked before access using `in` operator |
| `IndexError` | List access (empty lists) | Checked before access using length check |
| `TypeError` | Invalid argument types | Input validation prevents; generic catch as safety net |
| `AttributeError` | Missing object attributes | Defensive coding with `.get()` defaults |

---

### 3. Exception Handling Implementation

#### 3.1 Input Validation Pattern

```python
def get_validated_input(prompt, validator, error_msg, transform=None):
    """Generic input validation with retry loop."""
    while True:
        try:
            user_input = input(prompt).strip()
            if transform:
                user_input = transform(user_input)
            if validator(user_input):
                return user_input
            else:
                print(f"✗ {error_msg}")
        except KeyboardInterrupt:
            print("\n✗ Operation cancelled.")
            return None
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
            return None
```

**Applied In:** `add_student()`, `update_student()`, `get_menu_choice()`

---

#### 3.2 File Operation Pattern

```python
def safe_file_operation(operation, *args, **kwargs):
    """Wrapper for file operations with consistent error handling."""
    try:
        return operation(*args, **kwargs)
    except PermissionError:
        print("✗ Error: Permission denied. Cannot access file.")
        return False
    except json.JSONDecodeError:
        print("✗ Error: Corrupted data file.")
        return False
    except FileNotFoundError:
        print("ℹ File not found. Starting fresh.")
        return {}
    except Exception as e:
        print(f"✗ Unexpected file error: {e}")
        return False
```

**Applied In:** `save_data()`, `load_data()`, `save_report_card()`, `load_report_cards()`

---

#### 3.3 Menu Operation Pattern

```python
def main():
    students = load_data()  # Safe load with error handling
    
    while True:
        try:
            display_menu()
            choice = get_menu_choice()  # Validated input
            
            # Dispatch to functions - each handles its own exceptions
            if choice == 1:
                add_student(students)
            elif choice == 2:
                search_student(students)
            # ... other options
            elif choice == 12:
                save_data(students)  # Auto-save on exit
                break
                
        except KeyboardInterrupt:
            print("\n\nInterrupted. Saving and exiting...")
            save_data(students)
            break
        except Exception as e:
            # Ultimate safety net - should never reach here
            print(f"\n✗ Critical error: {e}")
            print("System will continue. Your data is safe in memory.")
            # Log for debugging: traceback.print_exc()
```

---

### 4. Exception Handling by Module

#### 4.1 Validation Module

```python
def validate_marks(marks):
    """No exceptions raised - returns bool."""
    try:
        return 0 <= float(marks) <= 100
    except (ValueError, TypeError):
        return False

def validate_roll_number(roll_number):
    """No exceptions raised - returns bool."""
    try:
        return roll_number.isalnum() and 4 <= len(roll_number) <= 10
    except AttributeError:
        return False

def validate_name(name):
    """No exceptions raised - returns bool."""
    try:
        trimmed = name.strip()
        return 0 < len(trimmed) <= 50
    except AttributeError:
        return False
```

**Strategy:** Validation functions never raise exceptions - they return `False` for any invalid input.

---

#### 4.2 Grade Calculation Module

```python
def calculate_average(marks):
    """Handles empty list, TypeError for non-iterable."""
    if not marks:  # Handles None, empty list
        return 0.0
    try:
        return round(sum(marks) / len(marks), 2)
    except TypeError:
        # marks is not iterable or contains non-numbers
        return 0.0

def calculate_grade(average):
    """No exceptions - handles any numeric input."""
    try:
        avg = float(average)
        for grade, boundary in GRADE_BOUNDARIES.items():
            if avg >= boundary:
                return grade
        return 'F'
    except (ValueError, TypeError):
        return 'F'
```

**Strategy:** Graceful defaults (0.0, 'F') for any invalid input rather than crashing.

---

#### 4.3 Student Management Module

```python
def add_student(students):
    try:
        # All input in validation loops with try/except
        roll_number = get_validated_roll_number()
        name = get_validated_name()
        age = get_validated_age()
        # ...
        
        students[roll_number] = student
        return True
        
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled.")
        return False
    except Exception as e:
        print(f"✗ Unexpected error adding student: {e}")
        return False
```

**Each function follows pattern:**
- Outer try/except catches `KeyboardInterrupt` and generic `Exception`
- Inner validation loops catch `ValueError` for type conversions
- Returns `bool` for success/failure
- Prints user-friendly messages

---

#### 4.4 File Handling Module

```python
def save_data(students):
    try:
        ensure_directories()
        with open(STUDENTS_FILE, 'w') as f:
            json.dump(students, f, indent=4, default=str)
        print("✓ Data saved successfully")
        return True
    except PermissionError:
        print("✗ Error: Permission denied. Cannot write to file.")
        return False
    except Exception as e:
        print(f"✗ Error saving data: {e}")
        return False

def load_data():
    try:
        if not os.path.exists(STUDENTS_FILE):
            print("ℹ No existing data file found.")
            return {}
        
        with open(STUDENTS_FILE, 'r') as f:
            data = json.load(f)
        print(f"✓ Data loaded: {len(data)} records")
        return data
    except json.JSONDecodeError:
        print("✗ Error: Corrupted data file. Starting fresh.")
        return {}
    except PermissionError:
        print("✗ Error: Permission denied. Cannot read file.")
        return {}
    except Exception as e:
        print(f"✗ Error loading data: {e}")
        return {}
```

---

#### 4.5 Report Generation Module

```python
def generate_report_card(students):
    try:
        roll_number = input("Enter Roll Number: ").strip().upper()
        
        if roll_number not in students:
            print(f"✗ Student {roll_number} not found.")
            return False
        
        student = students[roll_number]
        # ... generate report
        
        # Save to JSON archive
        save_report_card(report_card)
        
        # Save to text file
        with open(report_file, 'w') as f:
            f.write(formatted_report)
            
        return True
        
    except PermissionError:
        print("✗ Cannot write report file - permission denied.")
        return False
    except Exception as e:
        print(f"✗ Error generating report: {e}")
        return False
```

---

### 5. User-Facing Error Messages

#### 5.1 Standardized Message Format

All error messages follow this format:
```
✗ Error: [Specific description]
```
Success messages:
```
✓ [Action] completed successfully
```
Info messages:
```
ℹ [Information]
```

#### 5.2 Error Message Catalog

| Scenario | Message | Resolution |
|----------|---------|------------|
| Invalid marks | "Invalid marks. Must be a number between 0 and 100." | Re-enter valid marks |
| Duplicate roll number | "Student with roll number STU001 already exists." | Use different roll number |
| Student not found | "Student with roll number STU001 not found." | Check roll number, try search |
| Invalid roll format | "Invalid roll number. Must be 4-10 alphanumeric characters." | Enter valid format |
| Invalid name | "Invalid name. Must be 1-50 characters." | Enter valid name |
| Invalid age | "Invalid age. Must be between 10 and 30." | Enter valid age |
| No subjects | "At least one subject with marks is required." | Add at least one subject |
| File permission | "Permission denied. Cannot write/read to file." | Check file permissions |
| Corrupted file | "Corrupted data file. Starting with empty records." | System recovers automatically |
| Invalid menu choice | "Invalid choice. Please enter a number between 1 and 12." | Enter 1-12 |
| Operation cancelled | "Operation cancelled." | User pressed Ctrl+C |

---

### 6. Recovery Strategies

#### 6.1 Data Loss Prevention

| Risk | Mitigation |
|------|------------|
| Crash during save | In-memory data preserved; user can retry save |
| Corrupted JSON | Load returns empty dict; in-memory data (if any) preserved |
| Permission denied | Error reported; user can fix permissions and retry |
| Disk full | OSError caught; user can free space and retry |

#### 6.2 State Recovery

```python
# On any critical error in main loop:
except Exception as e:
    print(f"✗ Critical error: {e}")
    print("Your data is safe in memory. You can:")
    print("  1. Try saving (option 10)")
    print("  2. Continue working")
    print("  3. Exit and data will auto-save")
```

---

### 7. Logging & Debugging

#### 7.1 Console Output (Production)

- User-friendly messages only
- No stack traces shown to users
- Emoji indicators: ✓ Success, ✗ Error, ℹ Info

#### 7.2 Debug Mode (Development)

Enable detailed logging by setting environment variable:

```bash
export STUDENT_SYSTEM_DEBUG=1
python source_code/student_record_system.py
```

**Debug output includes:**
- Full traceback for all exceptions
- Function entry/exit logs
- Data state dumps
- File operation details

#### 7.3 Logging Implementation

```python
import os
import traceback

DEBUG = os.environ.get('STUDENT_SYSTEM_DEBUG') == '1'

def log_debug(message):
    if DEBUG:
        print(f"[DEBUG] {message}")

def log_exception(e):
    if DEBUG:
        traceback.print_exc()
    else:
        print(f"✗ Error: {e}")
```

---

### 8. Testing Exception Handling

#### 8.1 Test Cases (from Test_Cases.md)

| Test ID | Exception | Trigger | Verification |
|---------|-----------|---------|--------------|
| ET-001 | `ValueError` (age) | Input "abc" for age | Caught, retry loop |
| ET-002 | `ValueError` (marks) | Input "xyz" for marks | Caught, retry loop |
| ET-003 | `KeyboardInterrupt` | Ctrl+C during add | Clean exit to menu |
| ET-004 | `ValueError` (update) | Invalid age in update | Caught, keeps original |
| ET-005 | `PermissionError` (save) | Mock readonly dir | False returned, msg shown |
| ET-006 | `JSONDecodeError` | Corrupt JSON file | Empty dict, warning |
| ET-007 | `PermissionError` (load) | Mock unreadable file | Empty dict, error msg |
| ET-008 | Generic `Exception` | Any unexpected error | Caught, continues |
| ET-009 | `TypeError` (average) | Pass None to function | TypeError (expected) |
| ET-010 | `KeyboardInterrupt` (search) | Ctrl+C during search | Returns None cleanly |

#### 8.2 Chaos Testing

Manual testing scenarios:
1. **Pull power during save** - Verify data integrity on restart
2. **Delete file during operation** - Verify graceful handling
3. **Fill disk** - Verify ENOSPC handling
4. **Network drive disconnect** - Verify permission errors
5. **Rapid Ctrl+C** - Verify no zombie processes

---

### 9. Exception Handling Checklist

#### 9.1 For Each Function

- [ ] All `input()` calls wrapped in try/except
- [ ] All type conversions (`int()`, `float()`) wrapped
- [ ] All file operations wrapped
- [ ] All dictionary accesses checked with `in` or `.get()`
- [ ] All list accesses checked with length validation
- [ ] `KeyboardInterrupt` handled for user cancellation
- [ ] Generic `Exception` caught as safety net
- [ ] User-friendly error messages
- [ ] Function returns meaningful status (bool, None, default)
- [ ] In-memory state preserved on error

#### 9.2 For Main Loop

- [ ] Top-level try/except catches all unhandled exceptions
- [ ] Auto-save on any exit path (normal, error, interrupt)
- [ ] Clear error message without stack trace
- [ ] System returns to menu after any error
- [ ] Data integrity maintained

---

### 10. Compliance with Requirements

| Requirement | Implementation |
|-------------|----------------|
| Handle invalid marks | `validate_marks()` + try/except in input loops |
| Handle missing student records | Check `in students` before access |
| Handle incorrect roll numbers | `validate_roll_number()` + format check |
| Handle missing files | `FileNotFoundError` → empty dict |
| Handle invalid menu choices | Range validation in `get_menu_choice()` |
| Application continues on errors | All exceptions caught, menu loop continues |

---

*Document Version: 1.0*  
*Last Updated: November 2026*