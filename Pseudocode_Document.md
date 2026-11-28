# Pseudocode Document
## Student Record and Academic Management System - Version 3

---

### 1. Main Program Pseudocode

```
PROGRAM StudentRecordManagementSystem
    
    // Initialize system
    students ← LOAD_DATA()
    
    // Main loop
    WHILE TRUE DO
        DISPLAY_MENU()
        choice ← GET_MENU_CHOICE()
        
        CASE choice OF
            1:  ADD_STUDENT(students)
            2:  SEARCH_STUDENT(students)
            3:  SEARCH_BY_NAME(students)
            4:  UPDATE_STUDENT(students)
            5:  DELETE_STUDENT(students)
            6:  DISPLAY_ALL_STUDENTS(students)
            7:  GENERATE_REPORT_CARD(students)
            8:  GENERATE_CLASS_REPORT(students)
            9:  GENERATE_SUBJECT_REPORT(students)
            10: SAVE_DATA(students)
            11: students ← LOAD_DATA()
            12: 
                SAVE_DATA(students)
                DISPLAY "Thank you for using the system!"
                EXIT PROGRAM
            OTHERWISE:
                DISPLAY "Invalid choice. Please try again."
        END CASE
    END WHILE
END PROGRAM
```

---

### 2. Menu System Pseudocode

```
FUNCTION DISPLAY_MENU()
    PRINT "============================================================"
    PRINT "STUDENT RECORD MANAGEMENT SYSTEM - VERSION 3"
    PRINT "============================================================"
    PRINT "1.  Add New Student"
    PRINT "2.  Search Student by Roll Number"
    PRINT "3.  Search Students by Name"
    PRINT "4.  Update Student Record"
    5.  Delete Student Record"
    PRINT "6.  Display All Students"
    PRINT "7.  Generate Student Report Card"
    PRINT "8.  Generate Class Performance Report"
    PRINT "9.  Generate Subject-wise Report"
    PRINT "10. Save Data to File"
    PRINT "11. Load Data from File"
    PRINT "12. Exit"
    PRINT "============================================================"
END FUNCTION

FUNCTION GET_MENU_CHOICE() RETURNS INTEGER
    WHILE TRUE DO
        INPUT "Enter your choice (1-12): " → choice_str
        TRY
            choice ← INTEGER(choice_str)
            IF 1 ≤ choice ≤ 12 THEN
                RETURN choice
            ELSE
                PRINT "Invalid choice. Enter 1-12."
            END IF
        CATCH ValueError
            PRINT "Invalid input. Enter a number."
        END TRY
    END WHILE
END FUNCTION
```

---

### 3. Validation Pseudocode

```
FUNCTION VALIDATE_MARKS(marks) RETURNS BOOLEAN
    RETURN (marks ≥ 0) AND (marks ≤ 100)
END FUNCTION

FUNCTION VALIDATE_ROLL_NUMBER(roll_number) RETURNS BOOLEAN
    // Check: alphanumeric, length 4-10
    IF LENGTH(roll_number) < 4 OR LENGTH(roll_number) > 10 THEN
        RETURN FALSE
    END IF
    RETURN roll_number.ISALNUM()
END FUNCTION

FUNCTION VALIDATE_NAME(name) RETURNS BOOLEAN
    trimmed ← name.TRIM()
    RETURN (LENGTH(trimmed) > 0) AND (LENGTH(trimmed) ≤ 50)
END FUNCTION
```

---

### 4. Student Management Pseudocode

```
FUNCTION ADD_STUDENT(students) RETURNS BOOLEAN
    PRINT "ADD NEW STUDENT"
    
    // Get roll number with validation
    REPEAT
        INPUT "Enter Roll Number: " → roll_input
        roll_number ← roll_input.TRIM().UPPER()
        IF NOT VALIDATE_ROLL_NUMBER(roll_number) THEN
            PRINT "Invalid roll number. 4-10 alphanumeric chars."
        ELSE IF roll_number IN students THEN
            PRINT "Roll number already exists."
        ELSE
            EXIT LOOP
        END IF
    END REPEAT
    
    // Get name with validation
    REPEAT
        INPUT "Enter Student Name: " → name_input
        name ← name_input.TRIM()
        IF NOT VALIDATE_NAME(name) THEN
            PRINT "Invalid name. 1-50 characters."
        ELSE
            EXIT LOOP
        END IF
    END REPEAT
    
    // Get age with validation
    REPEAT
        INPUT "Enter Age: " → age_input
        TRY
            age ← INTEGER(age_input.TRIM())
            IF 10 ≤ age ≤ 30 THEN
                EXIT LOOP
            ELSE
                PRINT "Age must be 10-30."
            END IF
        CATCH ValueError
            PRINT "Invalid age format."
        END TRY
    END REPEAT
    
    // Get class
    REPEAT
        INPUT "Enter Class/Grade: " → class_input
        student_class ← class_input.TRIM()
        IF student_class IS EMPTY THEN
            PRINT "Class cannot be empty."
        ELSE
            EXIT LOOP
        END IF
    END REPEAT
    
    // Get subjects and marks
    subjects ← EMPTY MAP
    PRINT "Enter marks (Enter to finish):"
    REPEAT
        INPUT "Subject name: " → subject
        subject ← subject.TRIM()
        IF subject IS EMPTY THEN
            EXIT LOOP
        END IF
        
        REPEAT
            INPUT "Marks for " + subject + " (0-100): " → marks_input
            TRY
                marks ← FLOAT(marks_input.TRIM())
                IF VALIDATE_MARKS(marks) THEN
                    subjects[subject] ← marks
                    EXIT LOOP
                ELSE
                    PRINT "Marks must be 0-100."
                END IF
            CATCH ValueError
                PRINT "Enter a valid number."
            END TRY
        END REPEAT
    END REPEAT
    
    IF subjects IS EMPTY THEN
        PRINT "At least one subject required."
        RETURN FALSE
    END IF
    
    // Calculate statistics
    marks_list ← VALUES(subjects)
    average ← CALCULATE_AVERAGE(marks_list)
    grade ← CALCULATE_GRADE(average)
    
    // Create record
    student ← {
        "roll_number": roll_number,
        "name": name,
        "age": age,
        "class": student_class,
        "subjects": subjects,
        "average": average,
        "grade": grade,
        "date_added": NOW(),
        "date_modified": NOW()
    }
    
    students[roll_number] ← student
    PRINT "Student added! Average: " + average + "%, Grade: " + grade
    RETURN TRUE
END FUNCTION

FUNCTION SEARCH_STUDENT(students) RETURNS STUDENT OR NULL
    PRINT "SEARCH STUDENT"
    INPUT "Enter Roll Number: " → roll_input
    roll_number ← roll_input.TRIM().UPPER()
    
    IF roll_number IN students THEN
        student ← students[roll_number]
        DISPLAY_STUDENT(student)
        RETURN student
    ELSE
        PRINT "Student not found: " + roll_number
        RETURN NULL
    END IF
END FUNCTION

FUNCTION SEARCH_BY_NAME(students) RETURNS LIST OF STUDENT
    PRINT "SEARCH BY NAME"
    INPUT "Enter name to search: " → name_query
    name_query ← name_query.TRIM().LOWER()
    
    IF name_query IS EMPTY THEN
        PRINT "Name cannot be empty."
        RETURN EMPTY LIST
    END IF
    
    matches ← EMPTY LIST
    FOR EACH student IN VALUES(students) DO
        IF name_query IN student.name.LOWER() THEN
            APPEND student TO matches
        END IF
    END FOR
    
    IF matches NOT EMPTY THEN
        PRINT "Found " + LENGTH(matches) + " matches:"
        FOR i, student IN ENUMERATE(matches, 1) DO
            PRINT i + ". " + student.roll_number + " - " + student.name + " (Class: " + student.class + ")"
        END FOR
    ELSE
        PRINT "No matches found."
    END IF
    
    RETURN matches
END FUNCTION

FUNCTION UPDATE_STUDENT(students) RETURNS BOOLEAN
    PRINT "UPDATE STUDENT"
    INPUT "Enter Roll Number: " → roll_input
    roll_number ← roll_input.TRIM().UPPER()
    
    IF roll_number NOT IN students THEN
        PRINT "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    PRINT "Current: " + student.name + " (" + roll_number + ")"
    
    // Update name
    INPUT "Name [" + student.name + "]: " → new_name
    new_name ← new_name.TRIM()
    IF new_name NOT EMPTY AND VALIDATE_NAME(new_name) THEN
        student.name ← new_name
    END IF
    
    // Update age
    INPUT "Age [" + student.age + "]: " → new_age
    new_age ← new_age.TRIM()
    IF new_age NOT EMPTY THEN
        TRY
            age_val ← INTEGER(new_age)
            IF 10 ≤ age_val ≤ 30 THEN
                student.age ← age_val
            END IF
        CATCH ValueError
            // Ignore
        END TRY
    END IF
    
    // Update class
    INPUT "Class [" + student.class + "]: " → new_class
    new_class ← new_class.TRIM()
    IF new_class NOT EMPTY THEN
        student.class ← new_class
    END IF
    
    // Update subjects
    FOR EACH subject, marks IN student.subjects DO
        INPUT subject + " [" + marks + "]: " → new_marks
        new_marks ← new_marks.TRIM()
        IF new_marks.LOWER() = "del" THEN
            DELETE student.subjects[subject]
        ELSE IF new_marks NOT EMPTY THEN
            TRY
                marks_val ← FLOAT(new_marks)
                IF VALIDATE_MARKS(marks_val) THEN
                    student.subjects[subject] ← marks_val
                END IF
            CATCH ValueError
                // Ignore
            END TRY
        END IF
    END FOR
    
    // Add new subjects
    REPEAT
        INPUT "Add subject (Enter to finish): " → new_subject
        new_subject ← new_subject.TRIM()
        IF new_subject IS EMPTY THEN EXIT LOOP
        
        INPUT "Marks for " + new_subject + ": " → marks_input
        TRY
            marks_val ← FLOAT(marks_input.TRIM())
            IF VALIDATE_MARKS(marks_val) THEN
                student.subjects[new_subject] ← marks_val
            END IF
        CATCH ValueError
            // Ignore
        END TRY
    END REPEAT
    
    IF student.subjects IS EMPTY THEN
        PRINT "At least one subject required."
        RETURN FALSE
    END IF
    
    // Recalculate
    marks_list ← VALUES(student.subjects)
    student.average ← CALCULATE_AVERAGE(marks_list)
    student.grade ← CALCULATE_GRADE(student.average)
    student.date_modified ← NOW()
    
    PRINT "Updated! Average: " + student.average + "%, Grade: " + student.grade
    RETURN TRUE
END FUNCTION

FUNCTION DELETE_STUDENT(students) RETURNS BOOLEAN
    PRINT "DELETE STUDENT"
    INPUT "Enter Roll Number: " → roll_input
    roll_number ← roll_input.TRIM().UPPER()
    
    IF roll_number NOT IN students THEN
        PRINT "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    PRINT "Delete: " + student.name + " (" + roll_number + ")"
    INPUT "Confirm (yes/no): " → confirm
    confirm ← confirm.TRIM().LOWER()
    
    IF confirm = "yes" OR confirm = "y" THEN
        DELETE students[roll_number]
        PRINT "Deleted successfully!"
        RETURN TRUE
    ELSE
        PRINT "Cancelled."
        RETURN FALSE
    END IF
END FUNCTION
```

---

### 5. Display Pseudocode

```
FUNCTION DISPLAY_STUDENT(student)
    PRINT "============================================================"
    PRINT "STUDENT DETAILS"
    PRINT "============================================================"
    PRINT "Roll Number : " + student.roll_number
    PRINT "Name        : " + student.name
    PRINT "Age         : " + student.age
    PRINT "Class       : " + student.class
    PRINT "Date Added  : " + student.date_added[0:10]
    PRINT "Modified    : " + student.date_modified[0:10]
    PRINT "-----------------------------------------------------------"
    PRINT "Subject".LEFT_PAD(20) + "Marks".RIGHT_PAD(8)
    PRINT "-----------------------------------------------------------"
    FOR EACH subject, marks IN student.subjects DO
        PRINT subject.LEFT_PAD(20) + marks.RIGHT_PAD(8, 1)
    END FOR
    PRINT "-----------------------------------------------------------"
    PRINT "Average".LEFT_PAD(20) + student.average.RIGHT_PAD(8, 2) + "%"
    PRINT "Grade".LEFT_PAD(20) + student.grade.RIGHT_PAD(8)
    PRINT "Highest".LEFT_PAD(20) + MAX(VALUES(student.subjects)).RIGHT_PAD(8, 1)
    PRINT "Lowest".LEFT_PAD(20) + MIN(VALUES(student.subjects)).RIGHT_PAD(8, 1)
    PRINT "============================================================"
END FUNCTION

FUNCTION DISPLAY_ALL_STUDENTS(students)
    PRINT "============================================================"
    PRINT "ALL STUDENT RECORDS"
    PRINT "============================================================"
    
    IF students IS EMPTY THEN
        PRINT "No records found."
        RETURN
    END IF
    
    // Sort by roll number
    sorted_students ← SORTED(VALUES(students), KEY=lambda s: s.roll_number)
    
    PRINT "Roll No.".LEFT_PAD(12) + "Name".LEFT_PAD(25) + 
          "Class".LEFT_PAD(10) + "Subj".RIGHT_PAD(8) + 
          "Avg".RIGHT_PAD(7) + "Grade".RIGHT_PAD(6)
    PRINT "-".REPEAT(80)
    
    FOR EACH student IN sorted_students DO
        name ← student.name
        IF LENGTH(name) > 24 THEN name ← name[0:24]
        PRINT student.roll_number.LEFT_PAD(12) + 
              name.LEFT_PAD(25) + 
              student.class.LEFT_PAD(10) + 
              LENGTH(student.subjects).RIGHT_PAD(8) + 
              student.average.RIGHT_PAD(7, 2) + "%" + 
              student.grade.RIGHT_PAD(6)
    END FOR
    
    PRINT "-".REPEAT(80)
    PRINT "Total Students: " + LENGTH(students)
END FUNCTION
```

---

### 6. Grade Calculation Pseudocode

```
FUNCTION CALCULATE_GRADE(average_marks) RETURNS STRING
    // Grade boundaries in descending order
    boundaries ← [
        ("A+", 90), ("A", 80), ("B+", 70), ("B", 60),
        ("C+", 50), ("C", 40), ("D", 30), ("F", 0)
    ]
    
    FOR EACH (grade, boundary) IN boundaries DO
        IF average_marks ≥ boundary THEN
            RETURN grade
        END IF
    END FOR
    
    RETURN "F"
END FUNCTION

FUNCTION CALCULATE_AVERAGE(marks_list) RETURNS FLOAT
    IF marks_list IS EMPTY THEN
        RETURN 0.0
    END IF
    
    total ← SUM(marks_list)          // Built-in sum()
    count ← LENGTH(marks_list)       // Built-in len()
    average ← total / count
    
    RETURN ROUND(average, 2)         // 2 decimal places
END FUNCTION

FUNCTION CALCULATE_HIGHEST(marks_list) RETURNS FLOAT
    IF marks_list IS EMPTY THEN RETURN 0.0
    RETURN MAX(marks_list)           // Built-in max()
END FUNCTION

FUNCTION CALCULATE_LOWEST(marks_list) RETURNS FLOAT
    IF marks_list IS EMPTY THEN RETURN 0.0
    RETURN MIN(marks_list)           // Built-in min()
END FUNCTION
```

---

### 7. File Handling Pseudocode

```
FUNCTION ENSURE_DIRECTORIES()
    CREATE DIRECTORY "student_data" IF NOT EXISTS
    CREATE DIRECTORY "reports" IF NOT EXISTS
END FUNCTION

FUNCTION SAVE_DATA(students) RETURNS BOOLEAN
    ENSURE_DIRECTORIES()
    
    TRY
        OPEN "student_data/students.json" FOR WRITING AS file
        WRITE JSON_ENCODE(students, INDENT=4) TO file
        CLOSE file
        PRINT "Data saved to students.json"
        RETURN TRUE
    CATCH PermissionError
        PRINT "Error: Permission denied"
        RETURN FALSE
    CATCH Exception e
        PRINT "Error saving: " + e.MESSAGE
        RETURN FALSE
    END TRY
END FUNCTION

FUNCTION LOAD_DATA() RETURNS MAP
    IF FILE "student_data/students.json" NOT EXISTS THEN
        PRINT "No data file found. Starting empty."
        RETURN EMPTY MAP
    END IF
    
    TRY
        OPEN "student_data/students.json" FOR READING AS file
        data ← JSON_DECODE(file)
        CLOSE file
        PRINT "Loaded " + LENGTH(data) + " records"
        RETURN data
    CATCH JSONDecodeError
        PRINT "Corrupted file. Starting empty."
        RETURN EMPTY MAP
    CATCH PermissionError
        PRINT "Permission denied reading file."
        RETURN EMPTY MAP
    CATCH Exception e
        PRINT "Error loading: " + e.MESSAGE
        RETURN EMPTY MAP
    END TRY
END FUNCTION

FUNCTION SAVE_REPORT_CARD(report_card) RETURNS BOOLEAN
    ENSURE_DIRECTORIES()
    
    TRY
        report_cards ← LOAD_REPORT_CARDS()
        APPEND report_card TO report_cards
        
        OPEN "student_data/report_cards.json" FOR WRITING AS file
        WRITE JSON_ENCODE(report_cards, INDENT=4) TO file
        CLOSE file
        RETURN TRUE
    CATCH Exception e
        PRINT "Error saving report: " + e.MESSAGE
        RETURN FALSE
    END TRY
END FUNCTION

FUNCTION LOAD_REPORT_CARDS() RETURNS LIST
    IF FILE "student_data/report_cards.json" NOT EXISTS THEN
        RETURN EMPTY LIST
    END IF
    
    TRY
        OPEN "student_data/report_cards.json" FOR READING AS file
        data ← JSON_DECODE(file)
        CLOSE file
        RETURN data
    CATCH Exception
        RETURN EMPTY LIST
    END TRY
END FUNCTION
```

---

### 8. Report Generation Pseudocode

```
FUNCTION GENERATE_REPORT_CARD(students) RETURNS BOOLEAN
    PRINT "GENERATE REPORT CARD"
    INPUT "Enter Roll Number: " → roll_input
    roll_number ← roll_input.TRIM().UPPER()
    
    IF roll_number NOT IN students THEN
        PRINT "Student not found."
        RETURN FALSE
    END IF
    
    student ← students[roll_number]
    marks_list ← VALUES(student.subjects)
    
    // Statistics
    highest ← MAX(marks_list)
    lowest ← MIN(marks_list)
    total_subjects ← LENGTH(marks_list)
    
    // Create report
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
        "generated_on": NOW()
    }
    
    SAVE_REPORT_CARD(report_card)
    DISPLAY_REPORT_CARD(report_card)
    
    // Save text file
    filename ← "reports/report_" + roll_number + "_" + TODAY() + ".txt"
    WRITE_TEXT_REPORT(report_card, filename)
    PRINT "Saved to: " + filename
    
    RETURN TRUE
END FUNCTION

FUNCTION DISPLAY_REPORT_CARD(report)
    PRINT "============================================================"
    PRINT "REPORT CARD"
    PRINT "============================================================"
    PRINT "Name: " + report.name + " | Roll: " + report.roll_number
    PRINT "Class: " + report.class + " | Date: " + TODAY()
    PRINT "-----------------------------------------------------------"
    PRINT "Subject".LEFT_PAD(25) + "Marks".RIGHT_PAD(8) + "Status".RIGHT_PAD(10)
    PRINT "-----------------------------------------------------------"
    
    FOR EACH subject, marks IN report.subjects DO
        status ← "PASS" IF marks ≥ 40 ELSE "FAIL"
        PRINT subject.LEFT_PAD(25) + marks.RIGHT_PAD(8,1) + status.RIGHT_PAD(10)
    END FOR
    
    PRINT "-----------------------------------------------------------"
    PRINT "Average: " + report.average + "%"
    PRINT "Grade: " + report.grade
    PRINT "Highest: " + report.highest
    PRINT "Lowest: " + report.lowest
    PRINT "Subjects: " + report.total_subjects
    PRINT "============================================================"
END FUNCTION

FUNCTION GENERATE_CLASS_REPORT(students)
    PRINT "CLASS PERFORMANCE REPORT"
    
    IF students IS EMPTY THEN
        PRINT "No records."
        RETURN
    END IF
    
    // Group by class
    classes ← EMPTY MAP
    FOR EACH student IN VALUES(students) DO
        cls ← student.class
        IF cls NOT IN classes THEN classes[cls] ← EMPTY LIST
        APPEND student TO classes[cls]
    END FOR
    
    FOR EACH cls IN SORTED(KEYS(classes)) DO
        class_students ← classes[cls]
        PRINT "CLASS: " + cls + " (" + LENGTH(class_students) + " students)"
        
        averages ← [s.average FOR s IN class_students]
        class_avg ← CALCULATE_AVERAGE(averages)
        highest_avg ← MAX(averages)
        lowest_avg ← MIN(averages)
        
        PRINT "  Average: " + class_avg + "%"
        PRINT "  Highest: " + highest_avg + "%"
        PRINT "  Lowest: " + lowest_avg + "%"
        
        // Grade distribution
        grade_dist ← EMPTY MAP
        FOR EACH s IN class_students DO
            grade_dist[s.grade] ← grade_dist.GET(s.grade, 0) + 1
        END FOR
        
        PRINT "  Grade Distribution:"
        FOR grade IN ["A+","A","B+","B","C+","C","D","F"] DO
            IF grade IN grade_dist THEN
                PRINT "    " + grade + ": " + grade_dist[grade]
            END IF
        END FOR
        
        // Top 3
        top3 ← SORTED(class_students, KEY=lambda s: s.average, REVERSE=TRUE)[0:3]
        PRINT "  Top Performers:"
        FOR i, s IN ENUMERATE(top3, 1) DO
            PRINT "    " + i + ". " + s.name + " - " + s.average + "% (" + s.grade + ")"
        END FOR
    END FOR
END FUNCTION

FUNCTION GENERATE_SUBJECT_REPORT(students)
    PRINT "SUBJECT-WISE REPORT"
    
    IF students IS EMPTY THEN
        PRINT "No records."
        RETURN
    END IF
    
    // Collect all subjects
    all_subjects ← EMPTY SET
    FOR EACH student IN VALUES(students) DO
        all_subjects ← all_subjects UNION KEYS(student.subjects)
    END FOR
    
    FOR EACH subject IN SORTED(all_subjects) DO
        marks ← []
        FOR EACH student IN VALUES(students) DO
            IF subject IN student.subjects THEN
                APPEND student.subjects[subject] TO marks
            END IF
        END FOR
        
        IF marks NOT EMPTY THEN
            avg ← CALCULATE_AVERAGE(marks)
            high ← MAX(marks)
            low ← MIN(marks)
            pass ← COUNT(m FOR m IN marks IF m ≥ 40)
            fail ← LENGTH(marks) - pass
            
            PRINT subject + ":"
            PRINT "  Students: " + LENGTH(marks) + " | Avg: " + avg + "%"
            PRINT "  High: " + high + " | Low: " + low
            PRINT "  Pass: " + pass + " | Fail: " + fail
        END IF
    END FOR
END FUNCTION
```

---

### 9. Utility Functions Pseudocode

```
FUNCTION NOW() RETURNS STRING
    RETURN CURRENT_DATETIME_IN_ISO_FORMAT()
END FUNCTION

FUNCTION TODAY() RETURNS STRING
    RETURN CURRENT_DATE_IN_YYYYMMDD_FORMAT()
END FUNCTION

FUNCTION JSON_ENCODE(data, INDENT=4) RETURNS STRING
    RETURN JSON_SERIALIZATION_OF(data, INDENT)
END FUNCTION

FUNCTION JSON_DECODE(string) RETURNS OBJECT
    RETURN JSON_PARSING_OF(string)
END FUNCTION
```

---

### 10. Complete Program Structure

```
MODULE: student_record_system
├── CONSTANTS
│   ├── DATA_DIR, REPORTS_DIR
│   ├── STUDENTS_FILE, REPORT_CARDS_FILE
│   └── GRADE_BOUNDARIES
├── VALIDATION FUNCTIONS
│   ├── validate_marks()
│   ├── validate_roll_number()
│   └── validate_name()
├── GRADE CALCULATION
│   ├── calculate_grade()
│   ├── calculate_average()
│   ├── calculate_highest()
│   └── calculate_lowest()
├── FILE HANDLING
│   ├── ensure_directories()
│   ├── save_data()
│   ├── load_data()
│   ├── save_report_card()
│   └── load_report_cards()
├── STUDENT MANAGEMENT
│   ├── add_student()
│   ├── search_student()
│   ├── search_by_name()
│   ├── update_student()
│   ├── delete_student()
│   ├── display_student()
│   └── display_all_students()
├── REPORT GENERATION
│   ├── generate_report_card()
│   ├── generate_class_report()
│   └── generate_subject_report()
└── MAIN PROGRAM
    ├── display_menu()
    ├── get_menu_choice()
    └── main()
```

---

*Document Version: 1.0*  
*Last Updated: November 2026*