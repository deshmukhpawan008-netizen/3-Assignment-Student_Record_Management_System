# Algorithm Design Report
## Student Record and Academic Management System - Version 3

---

### 1. Overview

This document describes the algorithms for each module of the Student Record Management System. Each algorithm is designed following the principles of modularity, reusability, and efficiency.

---

### 2. Algorithms

#### 2.1 Student Registration Algorithm

**Algorithm:** `ADD_STUDENT(students)`

```
INPUT: students dictionary (roll_number → student_record)
OUTPUT: Updated students dictionary, Boolean success status

BEGIN
    DISPLAY "ADD NEW STUDENT"
    
    // Step 1: Get and validate roll number
    REPEAT
        roll_number ← INPUT "Enter Roll Number: " (uppercase, trimmed)
        IF NOT VALIDATE_ROLL_NUMBER(roll_number) THEN
            DISPLAY "Invalid roll number. Must be 4-10 alphanumeric characters."
        ELSE IF roll_number EXISTS IN students THEN
            DISPLAY "Student with roll number " + roll_number + " already exists."
        ELSE
            BREAK
        END IF
    UNTIL FALSE
    
    // Step 2: Get and validate name
    REPEAT
        name ← INPUT "Enter Student Name: " (trimmed)
        IF NOT VALIDATE_NAME(name) THEN
            DISPLAY "Invalid name. Must be 1-50 characters."
        ELSE
            BREAK
        END IF
    UNTIL FALSE
    
    // Step 3: Get and validate age
    REPEAT
        age_input ← INPUT "Enter Age: " (trimmed)
        TRY
            age ← INTEGER(age_input)
            IF age < 10 OR age > 30 THEN
                RAISE ValueError
            END IF
            BREAK
        CATCH ValueError
            DISPLAY "Invalid age. Must be between 10 and 30."
        END TRY
    UNTIL FALSE
    
    // Step 4: Get class
    REPEAT
        student_class ← INPUT "Enter Class/Grade: " (trimmed)
        IF student_class IS EMPTY THEN
            DISPLAY "Class cannot be empty."
        ELSE
            BREAK
        END IF
    UNTIL FALSE
    
    // Step 5: Get subjects and marks
    subjects ← EMPTY DICTIONARY
    DISPLAY "Enter marks for subjects (press Enter to finish):"
    REPEAT
        subject ← INPUT "Subject name (or Enter to finish): " (trimmed)
        IF subject IS EMPTY THEN
            BREAK
        END IF
        
        REPEAT
            marks_input ← INPUT "Marks for " + subject + " (0-100): " (trimmed)
            TRY
                marks ← FLOAT(marks_input)
                IF VALIDATE_MARKS(marks) THEN
                    subjects[subject] ← marks
                    BREAK
                ELSE
                    DISPLAY "Invalid marks. Must be between 0 and 100."
                END IF
            CATCH ValueError
                DISPLAY "Invalid input. Please enter a number."
            END TRY
        UNTIL FALSE
    UNTIL FALSE
    
    // Step 6: Validate at least one subject
    IF subjects IS EMPTY THEN
        DISPLAY "At least one subject with marks is required."
        RETURN FALSE
    END IF
    
    // Step 7: Calculate average and grade
    marks_list ← VALUES OF subjects
    average ← CALCULATE_AVERAGE(marks_list)
    grade ← CALCULATE_GRADE(average)
    
    // Step 8: Create student record
    student ← {
        "roll_number": roll_number,
        "name": name,
        "age": age,
        "class": student_class,
        "subjects": subjects,
        "average": average,
        "grade": grade,
        "date_added": CURRENT_TIMESTAMP(),
        "date_modified": CURRENT_TIMESTAMP()
    }
    
    students[roll_number] ← student
    DISPLAY "Student " + name + " (" + roll_number + ") added successfully!"
    DISPLAY "Average: " + average + "% | Grade: " + grade
    
    RETURN TRUE
END
```

**Time Complexity:** O(s) where s = number of subjects
**Space Complexity:** O(s)

---

#### 2.2 Student Search Algorithm (by Roll Number)

**Algorithm:** `SEARCH_STUDENT(students, roll_number)`

```
INPUT: students dictionary, roll_number string
OUTPUT: student record or NULL

BEGIN
    roll_number ← UPPERCASE(TRIM(roll_number))
    
    IF roll_number EXISTS IN students THEN
        RETURN students[roll_number]
    ELSE
        RETURN NULL
    END IF
END
```

**Time Complexity:** O(1) - Dictionary lookup
**Space Complexity:** O(1)

---

#### 2.3 Student Search Algorithm (by Name - Partial Match)

**Algorithm:** `SEARCH_BY_NAME(students, name_query)`

```
INPUT: students dictionary, name_query string
OUTPUT: List of matching student records

BEGIN
    name_query ← LOWERCASE(TRIM(name_query))
    matches ← EMPTY LIST
    
    FOR EACH student IN students VALUES DO
        IF name_query IS SUBSTRING OF LOWERCASE(student.name) THEN
            APPEND student TO matches
        END IF
    END FOR
    
    RETURN matches
END
```

**Time Complexity:** O(n × m) where n = number of students, m = average name length
**Space Complexity:** O(k) where k = number of matches

---

#### 2.4 Student Update Algorithm

**Algorithm:** `UPDATE_STUDENT(students, roll_number)`

```
INPUT: students dictionary, roll_number string
OUTPUT: Boolean success status

BEGIN
    roll_number ← UPPERCASE(TRIM(roll_number))
    
    IF roll_number NOT IN students THEN
        DISPLAY "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    DISPLAY current student details
    
    // Update name
    new_name ← INPUT "Name [" + student.name + "]: " (trimmed)
    IF new_name NOT EMPTY AND VALIDATE_NAME(new_name) THEN
        student.name ← new_name
    END IF
    
    // Update age
    new_age ← INPUT "Age [" + student.age + "]: " (trimmed)
    IF new_age NOT EMPTY THEN
        TRY
            age ← INTEGER(new_age)
            IF 10 ≤ age ≤ 30 THEN
                student.age ← age
            END IF
        CATCH ValueError
            // Keep original
        END TRY
    END IF
    
    // Update class
    new_class ← INPUT "Class [" + student.class + "]: " (trimmed)
    IF new_class NOT EMPTY THEN
        student.class ← new_class
    END IF
    
    // Update subjects/marks
    FOR EACH subject, marks IN student.subjects DO
        new_marks ← INPUT subject + " [" + marks + "]: " (trimmed)
        IF new_marks = "del" THEN
            DELETE student.subjects[subject]
        ELSE IF new_marks NOT EMPTY THEN
            TRY
                marks_val ← FLOAT(new_marks)
                IF VALIDATE_MARKS(marks_val) THEN
                    student.subjects[subject] ← marks_val
                END IF
            CATCH ValueError
                // Keep original
            END TRY
        END IF
    END FOR
    
    // Add new subjects
    REPEAT
        new_subject ← INPUT "Add new subject (or Enter): " (trimmed)
        IF new_subject IS EMPTY THEN BREAK
        
        marks_input ← INPUT "Marks for " + new_subject + ": "
        TRY
            marks_val ← FLOAT(marks_input)
            IF VALIDATE_MARKS(marks_val) THEN
                student.subjects[new_subject] ← marks_val
            END IF
        CATCH ValueError
            // Ignore
        END TRY
    UNTIL FALSE
    
    // Validate at least one subject
    IF student.subjects IS EMPTY THEN
        DISPLAY "At least one subject required."
        RETURN FALSE
    END IF
    
    // Recalculate
    marks_list ← VALUES OF student.subjects
    student.average ← CALCULATE_AVERAGE(marks_list)
    student.grade ← CALCULATE_GRADE(student.average)
    student.date_modified ← CURRENT_TIMESTAMP()
    
    DISPLAY "Student updated successfully!"
    RETURN TRUE
END
```

**Time Complexity:** O(s) where s = number of subjects
**Space Complexity:** O(1) - In-place update

---

#### 2.5 Student Delete Algorithm

**Algorithm:** `DELETE_STUDENT(students, roll_number)`

```
INPUT: students dictionary, roll_number string
OUTPUT: Boolean success status

BEGIN
    roll_number ← UPPERCASE(TRIM(roll_number))
    
    IF roll_number NOT IN students THEN
        DISPLAY "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    DISPLAY "Student to delete: " + student.name + " (" + roll_number + ")"
    
    confirm ← LOWERCASE(TRIM(INPUT "Are you sure? (yes/no): "))
    
    IF confirm = "yes" OR confirm = "y" THEN
        DELETE students[roll_number]
        DISPLAY "Student deleted successfully!"
        RETURN TRUE
    ELSE
        DISPLAY "Deletion cancelled."
        RETURN FALSE
    END IF
END
```

**Time Complexity:** O(1)
**Space Complexity:** O(1)

---

#### 2.6 Grade Calculation Algorithm

**Algorithm:** `CALCULATE_GRADE(average_marks)`

```
INPUT: average_marks (float, 0-100)
OUTPUT: grade (string)

BEGIN
    // Grade boundaries (descending order)
    boundaries ← [
        ("A+", 90), ("A", 80), ("B+", 70), ("B", 60),
        ("C+", 50), ("C", 40), ("D", 30), ("F", 0)
    ]
    
    FOR EACH (grade, boundary) IN boundaries DO
        IF average_marks ≥ boundary THEN
            RETURN grade
        END IF
    END FOR
    
    RETURN "F"  // Default fallback
END
```

**Time Complexity:** O(1) - Fixed 8 iterations
**Space Complexity:** O(1)

---

#### 2.7 Average Calculation Algorithm

**Algorithm:** `CALCULATE_AVERAGE(marks_list)`

```
INPUT: marks_list (list of floats)
OUTPUT: average (float, 2 decimal places)

BEGIN
    IF marks_list IS EMPTY THEN
        RETURN 0.0
    END IF
    
    total ← SUM(marks_list)  // Using built-in sum()
    count ← LENGTH(marks_list)  // Using built-in len()
    average ← total / count
    
    RETURN ROUND(average, 2)
END
```

**Time Complexity:** O(n) where n = number of marks
**Space Complexity:** O(1)

---

#### 2.8 Highest/Lowest Marks Algorithm

**Algorithm:** `CALCULATE_HIGHEST(marks_list)` / `CALCULATE_LOWEST(marks_list)`

```
INPUT: marks_list (list of floats)
OUTPUT: highest/lowest (float)

BEGIN
    IF marks_list IS EMPTY THEN
        RETURN 0.0
    END IF
    
    // Using built-in max() / min()
    RETURN MAX(marks_list)  // or MIN(marks_list)
END
```

**Time Complexity:** O(n)
**Space Complexity:** O(1)

---

#### 2.9 Data Persistence Algorithms

**Algorithm:** `SAVE_DATA(students)`

```
INPUT: students dictionary
OUTPUT: Boolean success

BEGIN
    ENSURE_DIRECTORIES_EXIST()
    
    TRY
        OPEN STUDENTS_FILE FOR WRITING
        WRITE JSON_ENCODE(students) TO FILE
        CLOSE FILE
        DISPLAY "Data saved successfully"
        RETURN TRUE
    CATCH PermissionError
        DISPLAY "Permission denied"
        RETURN FALSE
    CATCH Exception AS e
        DISPLAY "Error saving: " + e.message
        RETURN FALSE
    END TRY
END
```

**Algorithm:** `LOAD_DATA()`

```
INPUT: None
OUTPUT: students dictionary

BEGIN
    IF STUDENTS_FILE NOT EXISTS THEN
        DISPLAY "No existing data file"
        RETURN EMPTY DICTIONARY
    END IF
    
    TRY
        OPEN STUDENTS_FILE FOR READING
        data ← JSON_DECODE(FILE_CONTENTS)
        CLOSE FILE
        DISPLAY "Loaded " + LENGTH(data) + " records"
        RETURN data
    CATCH JSONDecodeError
        DISPLAY "Corrupted file, starting fresh"
        RETURN EMPTY DICTIONARY
    CATCH PermissionError
        DISPLAY "Permission denied"
        RETURN EMPTY DICTIONARY
    CATCH Exception AS e
        DISPLAY "Error loading: " + e.message
        RETURN EMPTY DICTIONARY
    END TRY
END
```

**Time Complexity:** O(n) for serialization/deserialization
**Space Complexity:** O(n)

---

#### 2.10 Report Card Generation Algorithm

**Algorithm:** `GENERATE_REPORT_CARD(students, roll_number)`

```
INPUT: students dictionary, roll_number string
OUTPUT: Boolean success

BEGIN
    roll_number ← UPPERCASE(TRIM(roll_number))
    
    IF roll_number NOT IN students THEN
        DISPLAY "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    marks_list ← VALUES OF student.subjects
    
    // Calculate statistics
    highest ← MAX(marks_list)
    lowest ← MIN(marks_list)
    total_subjects ← LENGTH(marks_list)
    
    // Create report card object
    report_card ← {
        "roll_number": roll_number,
        "name": student.name,
        "class": student.class,
        "subjects": student.subjects,
        "average": student.average,
        "grade": student.grade,
        "highest": highest,
        "lowest": lowest,
        "total_subjects": total_subjects,
        "generated_on": CURRENT_TIMESTAMP()
    }
    
    // Save to report cards file
    SAVE_REPORT_CARD(report_card)
    
    // Display formatted report
    DISPLAY_REPORT_CARD(report_card)
    
    // Save to text file in reports folder
    filename ← "report_" + roll_number + "_" + CURRENT_DATE() + ".txt"
    WRITE_FORMATTED_REPORT_TO_FILE(report_card, filename)
    
    DISPLAY "Report card saved to: " + filename
    RETURN TRUE
END
```

**Time Complexity:** O(s) where s = number of subjects
**Space Complexity:** O(s)

---

#### 2.11 Class Performance Report Algorithm

**Algorithm:** `GENERATE_CLASS_REPORT(students)`

```
INPUT: students dictionary
OUTPUT: None (displays report)

BEGIN
    IF students IS EMPTY THEN
        DISPLAY "No records found."
        RETURN
    END IF
    
    // Group by class
    classes ← EMPTY DICTIONARY (class_name → list of students)
    
    FOR EACH student IN students VALUES DO
        class_name ← student.class
        IF class_name NOT IN classes THEN
            classes[class_name] ← EMPTY LIST
        END IF
        APPEND student TO classes[class_name]
    END FOR
    
    // Process each class
    FOR EACH class_name IN SORTED KEYS OF classes DO
        class_students ← classes[class_name]
        
        DISPLAY "CLASS: " + class_name + " (" + LENGTH(class_students) + " students)"
        
        // Calculate averages
        all_averages ← [s.average FOR s IN class_students]
        class_avg ← CALCULATE_AVERAGE(all_averages)
        highest_avg ← MAX(all_averages)
        lowest_avg ← MIN(all_averages)
        
        DISPLAY "Class Average: " + class_avg
        DISPLAY "Highest: " + highest_avg
        DISPLAY "Lowest: " + lowest_avg
        
        // Grade distribution
        grade_dist ← EMPTY DICTIONARY
        FOR EACH student IN class_students DO
            grade_dist[student.grade] ← grade_dist.get(student.grade, 0) + 1
        END FOR
        
        FOR EACH grade IN ["A+", "A", "B+", "B", "C+", "C", "D", "F"] DO
            IF grade IN grade_dist THEN
                DISPLAY grade + ": " + grade_dist[grade] + " students"
            END IF
        END FOR
        
        // Top 3 performers
        top_students ← SORTED(class_students, KEY=average, REVERSE=TRUE)[:3]
        FOR i, student IN ENUMERATE(top_students, 1) DO
            DISPLAY i + ". " + student.name + " - " + student.average + "% (" + student.grade + ")"
        END FOR
    END FOR
END
```

**Time Complexity:** O(n log n) due to sorting
**Space Complexity:** O(n)

---

#### 2.12 Subject-wise Report Algorithm

**Algorithm:** `GENERATE_SUBJECT_REPORT(students)`

```
INPUT: students dictionary
OUTPUT: None (displays report)

BEGIN
    IF students IS EMPTY THEN
        DISPLAY "No records found."
        RETURN
    END IF
    
    // Collect all unique subjects
    all_subjects ← EMPTY SET
    FOR EACH student IN students VALUES DO
        all_subjects ← all_subjects UNION KEYS OF student.subjects
    END FOR
    
    FOR EACH subject IN SORTED(all_subjects) DO
        // Collect marks for this subject
        marks ← []
        FOR EACH student IN students VALUES DO
            IF subject IN student.subjects THEN
                APPEND student.subjects[subject] TO marks
            END IF
        END FOR
        
        IF marks NOT EMPTY THEN
            avg ← CALCULATE_AVERAGE(marks)
            highest ← MAX(marks)
            lowest ← MIN(marks)
            pass_count ← COUNT OF m IN marks WHERE m ≥ 40
            fail_count ← LENGTH(marks) - pass_count
            
            DISPLAY subject + ":"
            DISPLAY "  Students: " + LENGTH(marks) + " | Avg: " + avg + "%"
            DISPLAY "  Highest: " + highest + " | Lowest: " + lowest
            DISPLAY "  Pass: " + pass_count + " | Fail: " + fail_count
        END IF
    END FOR
END
```

**Time Complexity:** O(n × s) where n = students, s = subjects
**Space Complexity:** O(s)

---

### 3. Algorithm Complexity Summary

| Algorithm | Time Complexity | Space Complexity |
|-----------|-----------------|------------------|
| Add Student | O(s) | O(s) |
| Search by Roll | O(1) | O(1) |
| Search by Name | O(n × m) | O(k) |
| Update Student | O(s) | O(1) |
| Delete Student | O(1) | O(1) |
| Calculate Grade | O(1) | O(1) |
| Calculate Average | O(n) | O(1) |
| Calculate Highest/Lowest | O(n) | O(1) |
| Save Data | O(n) | O(n) |
| Load Data | O(n) | O(n) |
| Generate Report Card | O(s) | O(s) |
| Class Report | O(n log n) | O(n) |
| Subject Report | O(n × s) | O(s) |

Where:
- n = number of students
- s = number of subjects per student
- m = average name length
- k = number of matches

---

### 4. Built-in Functions Utilization

| Function | Used In | Purpose |
|----------|---------|---------|
| `sum()` | `calculate_average()` | Sum of marks |
| `len()` | `calculate_average()`, `display_all_students()` | Count elements |
| `max()` | `calculate_highest()`, `class_report` | Find maximum |
| `min()` | `calculate_lowest()`, `class_report` | Find minimum |
| `sorted()` | `display_all_students()`, `class_report` | Sort records |
| `enumerate()` | `display_all_students()`, `class_report` | Indexed iteration |
| `zip()` | Potential: parallel iteration | Combine iterables |
| `round()` | `calculate_average()` | Decimal precision |
| `isalnum()` | `validate_roll_number()` | Alphanumeric check |
| `upper()`, `lower()`, `strip()` | All input handling | String normalization |
| `json.dump/load` | File handling | Serialization |
| `datetime.isoformat()` | Timestamps | Standardized dates |

---

*Document Version: 1.0*  
*Last Updated: November 2026*