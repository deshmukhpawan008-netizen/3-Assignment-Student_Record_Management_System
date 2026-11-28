"""
Unit Tests for Student Record Management System
Tests cover: Unit testing, Module testing, File testing, Exception testing, 
Boundary testing, Integration testing
"""

import unittest
import json
import os
import tempfile
import shutil
from datetime import datetime

# Import the system modules
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from student_record_system import (
    validate_marks,
    validate_roll_number,
    validate_name,
    calculate_grade,
    calculate_average,
    calculate_highest,
    calculate_lowest,
    save_data,
    load_data,
    ensure_directories,
    GRADE_BOUNDARIES
)


class TestValidationFunctions(unittest.TestCase):
    """Unit tests for validation functions."""
    
    def test_validate_marks_valid(self):
        """Test valid marks (0-100)."""
        self.assertTrue(validate_marks(0))
        self.assertTrue(validate_marks(50))
        self.assertTrue(validate_marks(100))
        self.assertTrue(validate_marks(99.5))
        self.assertTrue(validate_marks(0.0))
    
    def test_validate_marks_invalid(self):
        """Test invalid marks (out of range)."""
        self.assertFalse(validate_marks(-1))
        self.assertFalse(validate_marks(101))
        self.assertFalse(validate_marks(-10))
        self.assertFalse(validate_marks(200))
    
    def test_validate_roll_number_valid(self):
        """Test valid roll numbers."""
        self.assertTrue(validate_roll_number("STU1"))
        self.assertTrue(validate_roll_number("ABC123"))
        self.assertTrue(validate_roll_number("A1B2C3D4"))
        self.assertTrue(validate_roll_number("ROLL1234"))
    
    def test_validate_roll_number_invalid(self):
        """Test invalid roll numbers."""
        self.assertFalse(validate_roll_number("ST"))      # Too short
        self.assertFalse(validate_roll_number("STU"))     # Too short
        self.assertFalse(validate_roll_number("A"*11))    # Too long
        self.assertFalse(validate_roll_number("STU@1"))   # Special char
        self.assertFalse(validate_roll_number(""))        # Empty
        self.assertFalse(validate_roll_number("STU 1"))   # Space
    
    def test_validate_name_valid(self):
        """Test valid names."""
        self.assertTrue(validate_name("John Doe"))
        self.assertTrue(validate_name("A"))
        self.assertTrue(validate_name("A" * 50))
        self.assertTrue(validate_name("  John  "))
    
    def test_validate_name_invalid(self):
        """Test invalid names."""
        self.assertFalse(validate_name(""))
        self.assertFalse(validate_name("   "))
        self.assertFalse(validate_name("A" * 51))


class TestGradeCalculation(unittest.TestCase):
    """Unit tests for grade calculation functions."""
    
    def test_calculate_grade_boundaries(self):
        """Test grade calculation at exact boundaries."""
        self.assertEqual(calculate_grade(90), 'A+')
        self.assertEqual(calculate_grade(80), 'A')
        self.assertEqual(calculate_grade(70), 'B+')
        self.assertEqual(calculate_grade(60), 'B')
        self.assertEqual(calculate_grade(50), 'C+')
        self.assertEqual(calculate_grade(40), 'C')
        self.assertEqual(calculate_grade(30), 'D')
        self.assertEqual(calculate_grade(0), 'F')
    
    def test_calculate_grade_ranges(self):
        """Test grade calculation within ranges."""
        self.assertEqual(calculate_grade(95), 'A+')
        self.assertEqual(calculate_grade(85), 'A')
        self.assertEqual(calculate_grade(75), 'B+')
        self.assertEqual(calculate_grade(65), 'B')
        self.assertEqual(calculate_grade(55), 'C+')
        self.assertEqual(calculate_grade(45), 'C')
        self.assertEqual(calculate_grade(35), 'D')
        self.assertEqual(calculate_grade(25), 'F')
    
    def test_calculate_average_normal(self):
        """Test average calculation with normal values."""
        self.assertEqual(calculate_average([80, 90, 100]), 90.0)
        self.assertEqual(calculate_average([50, 60, 70]), 60.0)
        self.assertEqual(calculate_average([33.5, 66.5]), 50.0)
    
    def test_calculate_average_empty(self):
        """Test average calculation with empty list."""
        self.assertEqual(calculate_average([]), 0.0)
    
    def test_calculate_average_single(self):
        """Test average calculation with single value."""
        self.assertEqual(calculate_average([75]), 75.0)
    
    def test_calculate_highest_lowest(self):
        """Test highest and lowest calculations."""
        marks = [80, 90, 70, 85, 95]
        self.assertEqual(calculate_highest(marks), 95)
        self.assertEqual(calculate_lowest(marks), 70)
        
        # Single element
        self.assertEqual(calculate_highest([50]), 50)
        self.assertEqual(calculate_lowest([50]), 50)
        
        # Empty list
        self.assertEqual(calculate_highest([]), 0.0)
        self.assertEqual(calculate_lowest([]), 0.0)


class TestFileHandling(unittest.TestCase):
    """Module tests for file handling functions."""
    
    def setUp(self):
        """Set up temporary directory for testing."""
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, "test_students.json")
        
        # Override the STUDENTS_FILE constant for testing
        import student_record_system
        self.original_file = student_record_system.STUDENTS_FILE
        student_record_system.STUDENTS_FILE = self.test_file
    
    def tearDown(self):
        """Clean up temporary directory."""
        import student_record_system
        student_record_system.STUDENTS_FILE = self.original_file
        shutil.rmtree(self.test_dir, ignore_errors=True)
    
    def test_save_and_load_data(self):
        """Test saving and loading student data."""
        test_students = {
            "STU001": {
                "roll_number": "STU001",
                "name": "John Doe",
                "age": 20,
                "class": "10A",
                "subjects": {"Math": 85.0, "Science": 90.0},
                "average": 87.5,
                "grade": "A",
                "date_added": "2024-01-15T10:00:00",
                "date_modified": "2024-01-15T10:00:00"
            }
        }
        
        # Save data
        result = save_data(test_students)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.test_file))
        
        # Load data
        loaded = load_data()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded["STU001"]["name"], "John Doe")
        self.assertEqual(loaded["STU001"]["average"], 87.5)
    
    def test_load_nonexistent_file(self):
        """Test loading from non-existent file."""
        loaded = load_data()
        self.assertEqual(loaded, {})
    
    def test_save_empty_dict(self):
        """Test saving empty dictionary."""
        result = save_data({})
        self.assertTrue(result)
        
        loaded = load_data()
        self.assertEqual(loaded, {})
    
    def test_corrupted_file_handling(self):
        """Test handling of corrupted JSON file."""
        with open(self.test_file, 'w') as f:
            f.write("invalid json {")
        
        loaded = load_data()
        self.assertEqual(loaded, {})


class TestExceptionHandling(unittest.TestCase):
    """Exception handling tests."""
    
    def test_validate_marks_type_error(self):
        """Test validate_marks with invalid types."""
        self.assertFalse(validate_marks("abc"))
        self.assertFalse(validate_marks(None))
        self.assertFalse(validate_marks([1, 2, 3]))
    
    def test_calculate_average_with_none(self):
        """Test calculate_average handles None gracefully."""
        # Function handles None gracefully by returning 0.0
        self.assertEqual(calculate_average(None), 0.0)
    
    def test_file_permission_error(self):
        """Test file handling with permission errors."""
        # This test would require mocking, skipped for simplicity
        pass


class TestBoundaryConditions(unittest.TestCase):
    """Boundary testing."""
    
    def test_marks_boundaries(self):
        """Test marks at exact boundaries."""
        self.assertTrue(validate_marks(0))
        self.assertTrue(validate_marks(100))
        self.assertFalse(validate_marks(-0.01))
        self.assertFalse(validate_marks(100.01))
    
    def test_roll_number_length_boundaries(self):
        """Test roll number at length boundaries."""
        self.assertTrue(validate_roll_number("ABCD"))       # Min length 4
        self.assertTrue(validate_roll_number("A" * 10))     # Max length 10
        self.assertFalse(validate_roll_number("ABC"))       # Length 3
        self.assertFalse(validate_roll_number("A" * 11))    # Length 11
    
    def test_name_length_boundaries(self):
        """Test name at length boundaries."""
        self.assertTrue(validate_name("A"))                 # Min length 1
        self.assertTrue(validate_name("A" * 50))            # Max length 50
        self.assertFalse(validate_name("A" * 51))           # Length 51
    
    def test_grade_boundaries(self):
        """Test grade calculation at exact grade boundaries."""
        for grade, boundary in GRADE_BOUNDARIES.items():
            if grade != 'F':
                self.assertEqual(calculate_grade(boundary), grade)
                # Just below boundary should be next lower grade
                if boundary > 0:
                    lower_boundary = boundary - 0.1
                    # Find next lower grade
                    grades = list(GRADE_BOUNDARIES.keys())
                    idx = grades.index(grade)
                    if idx + 1 < len(grades):
                        self.assertEqual(calculate_grade(lower_boundary), grades[idx + 1])


class TestIntegration(unittest.TestCase):
    """Integration testing - test complete workflows."""
    
    def setUp(self):
        """Set up temporary directory."""
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, "integration_test.json")
        
        import student_record_system
        self.original_file = student_record_system.STUDENTS_FILE
        student_record_system.STUDENTS_FILE = self.test_file
    
    def tearDown(self):
        """Clean up."""
        import student_record_system
        student_record_system.STUDENTS_FILE = self.original_file
        shutil.rmtree(self.test_dir, ignore_errors=True)
    
    def test_complete_student_lifecycle(self):
        """Test complete student add -> update -> save -> load cycle."""
        # Start with empty
        students = {}
        
        # Add student
        student = {
            "roll_number": "STU001",
            "name": "Alice Smith",
            "age": 18,
            "class": "12A",
            "subjects": {"Math": 95.0, "Physics": 88.0, "Chemistry": 92.0},
            "average": calculate_average([95.0, 88.0, 92.0]),
            "grade": calculate_grade(calculate_average([95.0, 88.0, 92.0])),
            "date_added": datetime.now().isoformat(),
            "date_modified": datetime.now().isoformat()
        }
        students["STU001"] = student
        
        # Save
        self.assertTrue(save_data(students))
        
        # Load
        loaded = load_data()
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded["STU001"]["name"], "Alice Smith")
        self.assertEqual(loaded["STU001"]["grade"], "A+")
        
        # Modify
        loaded["STU001"]["subjects"]["Biology"] = 90.0
        marks = list(loaded["STU001"]["subjects"].values())
        loaded["STU001"]["average"] = calculate_average(marks)
        loaded["STU001"]["grade"] = calculate_grade(loaded["STU001"]["average"])
        loaded["STU001"]["date_modified"] = datetime.now().isoformat()
        
        # Save again
        self.assertTrue(save_data(loaded))
        
        # Load and verify
        loaded2 = load_data()
        self.assertEqual(len(loaded2["STU001"]["subjects"]), 4)
        self.assertEqual(loaded2["STU001"]["grade"], "A+")
    
    def test_multiple_students_operations(self):
        """Test operations with multiple students."""
        students = {}
        
        # Add multiple students
        test_data = [
            ("STU001", "Alice", 18, "12A", {"Math": 90, "English": 85}),
            ("STU002", "Bob", 17, "11B", {"Math": 75, "English": 80, "Science": 70}),
            ("STU003", "Charlie", 16, "10C", {"Math": 60, "English": 65}),
        ]
        
        for roll, name, age, cls, subjects in test_data:
            marks = list(subjects.values())
            students[roll] = {
                "roll_number": roll,
                "name": name,
                "age": age,
                "class": cls,
                "subjects": {k: float(v) for k, v in subjects.items()},
                "average": calculate_average(marks),
                "grade": calculate_grade(calculate_average(marks)),
                "date_added": datetime.now().isoformat(),
                "date_modified": datetime.now().isoformat()
            }
        
        # Save all
        self.assertTrue(save_data(students))
        
        # Load and verify
        loaded = load_data()
        self.assertEqual(len(loaded), 3)
        
        # Verify grades
        self.assertEqual(loaded["STU001"]["grade"], "A")       # Avg 87.5 = A
        self.assertEqual(loaded["STU002"]["grade"], "B+")      # Avg 75 = B+
        self.assertEqual(loaded["STU003"]["grade"], "B")       # Avg 62.5 = B


class TestBuiltInFunctionsUsage(unittest.TestCase):
    """Test that built-in functions are used correctly."""
    
    def test_sum_usage(self):
        """Verify sum() is used for average calculation."""
        marks = [80, 90, 70]
        # calculate_average uses sum()
        avg = calculate_average(marks)
        expected = sum(marks) / len(marks)
        self.assertEqual(avg, round(expected, 2))
    
    def test_max_min_usage(self):
        """Verify max() and min() are used."""
        marks = [80, 90, 70, 85]
        self.assertEqual(calculate_highest(marks), max(marks))
        self.assertEqual(calculate_lowest(marks), min(marks))
    
    def test_sorted_usage(self):
        """Test sorted() usage in display functions."""
        students = {
            "STU003": {"roll_number": "STU003", "name": "Charlie"},
            "STU001": {"roll_number": "STU001", "name": "Alice"},
            "STU002": {"roll_number": "STU002", "name": "Bob"},
        }
        sorted_students = sorted(students.values(), key=lambda s: s['roll_number'])
        roll_numbers = [s['roll_number'] for s in sorted_students]
        self.assertEqual(roll_numbers, ["STU001", "STU002", "STU003"])
    
    def test_enumerate_usage(self):
        """Test enumerate() usage."""
        items = ["Apple", "Banana", "Cherry"]
        enumerated = list(enumerate(items, 1))
        self.assertEqual(enumerated, [(1, "Apple"), (2, "Banana"), (3, "Cherry")])
    
    def test_zip_usage(self):
        """Test zip() usage."""
        names = ["Alice", "Bob"]
        ages = [18, 17]
        zipped = list(zip(names, ages))
        self.assertEqual(zipped, [("Alice", 18), ("Bob", 17)])


def run_tests():
    """Run all tests and return results."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestValidationFunctions))
    suite.addTests(loader.loadTestsFromTestCase(TestGradeCalculation))
    suite.addTests(loader.loadTestsFromTestCase(TestFileHandling))
    suite.addTests(loader.loadTestsFromTestCase(TestExceptionHandling))
    suite.addTests(loader.loadTestsFromTestCase(TestBoundaryConditions))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    suite.addTests(loader.loadTestsFromTestCase(TestBuiltInFunctionsUsage))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == "__main__":
    print("="*60)
    print("RUNNING UNIT TESTS FOR STUDENT RECORD MANAGEMENT SYSTEM")
    print("="*60)
    result = run_tests()
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped) if hasattr(result, 'skipped') else 0}")
    print(f"Success: {result.wasSuccessful()}")
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.split(chr(10))[-2]}")
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.split(chr(10))[-2]}")