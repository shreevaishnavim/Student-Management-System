"""Unit tests for the Student Management System."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main as cli_main
from linkedlist import StudentLinkedList
from student import StudentNode


class TestStudentNode(unittest.TestCase):
    """Tests for StudentNode validation, calculations, and formatting."""

    def test_valid_student_node_creation(self):
        """A StudentNode should store ID, name, 5 marks, and next=None."""
        node = StudentNode("101", "Alice", [90, 85, 88, 92, 95])
        self.assertEqual(node.student_id, "101")
        self.assertEqual(node.name, "Alice")
        self.assertEqual(node.marks, [90, 85, 88, 92, 95])
        self.assertIsNone(node.next)

    def test_validate_exactly_five_marks(self):
        """Reject mark collections that are not a list of exactly 5 marks."""
        for bad_marks in ([90, 80, 70, 60], [90, 80, 70, 60, 50, 40], [], (90, 80, 70, 60, 50), None):
            with self.assertRaises(ValueError):
                StudentNode("101", "Alice", bad_marks)

    def test_reject_marks_below_zero_or_above_hundred(self):
        """Reject marks < 0, > 100, non-finite floats, booleans, or non-numbers."""
        invalid_cases = [
            [-1, 80, 80, 80, 80],
            [80, 101, 80, 80, 80],
            [80, 80, float("nan"), 80, 80],
            [80, 80, float("inf"), 80, 80],
            [True, 80, 80, 80, 80],
            ["90", 80, 80, 80, 80],
        ]
        for bad_marks in invalid_cases:
            with self.assertRaises(ValueError):
                StudentNode("101", "Alice", bad_marks)

    def test_reject_invalid_id_and_name(self):
        """Reject empty/None student IDs and empty/non-string names."""
        with self.assertRaises(ValueError):
            StudentNode("", "Alice", [80, 80, 80, 80, 80])
        with self.assertRaises(ValueError):
            StudentNode("   ", "Alice", [80, 80, 80, 80, 80])
        with self.assertRaises(ValueError):
            StudentNode(None, "Alice", [80, 80, 80, 80, 80])
        with self.assertRaises(ValueError):
            StudentNode("101", "", [80, 80, 80, 80, 80])
        with self.assertRaises(ValueError):
            StudentNode("101", 123, [80, 80, 80, 80, 80])

    def test_calculate_total(self):
        """Calculate total marks across all five subjects."""
        node = StudentNode("101", "Alice", [95, 92, 90, 94, 89])
        self.assertEqual(node.calculate_total(), 460)

    def test_calculate_average(self):
        """Calculate average marks across all five subjects."""
        node = StudentNode("102", "Bob", [75, 80, 70, 72, 78])
        self.assertAlmostEqual(node.calculate_average(), 75.0)

    def test_calculate_grades(self):
        """Calculate grades A, B, C, D, and F including boundary averages."""
        self.assertEqual(StudentNode("1", "A", [90, 90, 90, 90, 90]).calculate_grade(), "A")
        self.assertEqual(StudentNode("2", "B", [89, 90, 90, 90, 90]).calculate_grade(), "B")
        self.assertEqual(StudentNode("3", "B2", [80, 80, 80, 80, 80]).calculate_grade(), "B")
        self.assertEqual(StudentNode("4", "C", [70, 70, 70, 70, 70]).calculate_grade(), "C")
        self.assertEqual(StudentNode("5", "D", [60, 60, 60, 60, 60]).calculate_grade(), "D")
        self.assertEqual(StudentNode("6", "F", [59, 60, 60, 60, 60]).calculate_grade(), "F")
        self.assertEqual(StudentNode("7", "F2", [0, 0, 0, 0, 0]).calculate_grade(), "F")


class TestStudentLinkedList(unittest.TestCase):
    """Tests for StudentLinkedList operations and pointer integrity."""

    def setUp(self):
        self.students = StudentLinkedList()

    def test_add_single_student(self):
        """Adding one student sets head to that node."""
        node = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        self.assertIs(self.students.head, node)
        self.assertIsNone(self.students.head.next)

    def test_add_multiple_students(self):
        """Adding multiple students appends nodes at the end in insertion order."""
        n1 = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        n2 = self.students.add_student("102", "Bob", [80, 80, 80, 80, 80])
        n3 = self.students.add_student("103", "Charlie", [70, 70, 70, 70, 70])

        self.assertIs(self.students.head, n1)
        self.assertIs(self.students.head.next, n2)
        self.assertIs(self.students.head.next.next, n3)
        self.assertIsNone(n3.next)

    def test_prevent_duplicate_student_ids(self):
        """Adding a student with an existing ID raises ValueError."""
        self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        with self.assertRaises(ValueError):
            self.students.add_student("101", "Another Alice", [80, 80, 80, 80, 80])
        with self.assertRaises(ValueError):
            self.students.add_student(" 101 ", "Trimmed Dup", [80, 80, 80, 80, 80])

    def test_search_existing_and_nonexistent_student(self):
        """Search returns the matching StudentNode or None when absent."""
        self.assertIsNone(self.students.search_student("101"))

        n1 = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        n2 = self.students.add_student("102", "Bob", [80, 80, 80, 80, 80])

        self.assertIs(self.students.search_student("101"), n1)
        self.assertIs(self.students.search_student(" 102 "), n2)
        self.assertIsNone(self.students.search_student("999"))

    def test_display_students_empty_and_populated(self):
        """Display prints empty notice on empty list and all records otherwise."""
        empty_out = io.StringIO()
        with redirect_stdout(empty_out):
            self.students.display_students()
        self.assertIn("empty", empty_out.getvalue().lower())

        self.students.add_student("101", "Alice", [95, 92, 90, 94, 89])
        self.students.add_student("102", "Bob", [75, 80, 70, 72, 78])

        populated_out = io.StringIO()
        with redirect_stdout(populated_out):
            self.students.display_students()
        output = populated_out.getvalue()
        self.assertIn("ID: 101 | Name: Alice", output)
        self.assertIn("ID: 102 | Name: Bob", output)
        self.assertIn("Grade: A", output)
        self.assertIn("Grade: C", output)

    def test_update_student_details_and_invalid_cases(self):
        """Updating modifies name and marks in place while preserving next pointer."""
        n1 = self.students.add_student("101", "Alice", [80, 80, 80, 80, 80])
        n2 = self.students.add_student("102", "Bob", [70, 70, 70, 70, 70])

        result = self.students.update_student("101", "Alicia", [95, 95, 95, 95, 95])
        self.assertTrue(result)
        self.assertEqual(n1.name, "Alicia")
        self.assertEqual(n1.marks, [95, 95, 95, 95, 95])
        self.assertIs(n1.next, n2)

        # Updating a nonexistent student prints a message and returns False
        missing_out = io.StringIO()
        with redirect_stdout(missing_out):
            missing_result = self.students.update_student("999", "Ghost", [80, 80, 80, 80, 80])
        self.assertFalse(missing_result)
        self.assertIn("not found", missing_out.getvalue().lower())

        # Invalid name or marks during update raises ValueError without corrupting node
        with self.assertRaises(ValueError):
            self.students.update_student("101", "", [90, 90, 90, 90, 90])
        with self.assertRaises(ValueError):
            self.students.update_student("101", "Alicia", [105, 90, 90, 90, 90])
        self.assertEqual(n1.marks, [95, 95, 95, 95, 95])

    def test_delete_first_node(self):
        """Deleting the head node advances head to the second node (or None)."""
        n1 = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        n2 = self.students.add_student("102", "Bob", [80, 80, 80, 80, 80])

        self.assertTrue(self.students.delete_student("101"))
        self.assertIs(self.students.head, n2)
        self.assertIsNone(self.students.search_student("101"))

        # Deleting the only remaining node leaves head as None
        self.assertTrue(self.students.delete_student("102"))
        self.assertIsNone(self.students.head)
        self.assertNotEqual(n1, self.students.head)

    def test_delete_middle_node(self):
        """Deleting a middle node links the previous node directly to current.next."""
        n1 = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        self.students.add_student("102", "Bob", [80, 80, 80, 80, 80])
        n3 = self.students.add_student("103", "Charlie", [70, 70, 70, 70, 70])

        self.assertTrue(self.students.delete_student("102"))
        self.assertIs(self.students.head, n1)
        self.assertIs(n1.next, n3)
        self.assertIsNone(self.students.search_student("102"))

    def test_delete_last_node(self):
        """Deleting the last node sets the previous node's next pointer to None."""
        n1 = self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        n2 = self.students.add_student("102", "Bob", [80, 80, 80, 80, 80])
        self.students.add_student("103", "Charlie", [70, 70, 70, 70, 70])

        self.assertTrue(self.students.delete_student("103"))
        self.assertIs(self.students.head, n1)
        self.assertIs(n1.next, n2)
        self.assertIsNone(n2.next)
        self.assertIsNone(self.students.search_student("103"))

    def test_delete_from_empty_and_nonexistent_id(self):
        """Deleting from an empty list or with a missing ID returns False cleanly."""
        empty_out = io.StringIO()
        with redirect_stdout(empty_out):
            self.assertFalse(self.students.delete_student("101"))
        self.assertIn("empty", empty_out.getvalue().lower())

        self.students.add_student("101", "Alice", [90, 90, 90, 90, 90])
        missing_out = io.StringIO()
        with redirect_stdout(missing_out):
            self.assertFalse(self.students.delete_student("999"))
        self.assertIn("not found", missing_out.getvalue().lower())


class TestCLIApplication(unittest.TestCase):
    """Integration tests for the menu-driven CLI in main.py."""

    def test_all_menu_options_and_invalid_inputs(self):
        """Exercise all 7 menu options plus invalid menu choices and invalid marks."""
        simulated_inputs = [
            "invalid",  # Invalid menu choice
            "9",        # Out-of-range menu choice
            "1", "", "101", "", "Alice", "105", "nan", "abc", "95", "92", "90", "94", "89",
            "1", "101", "Dup", "80", "80", "80", "80", "80",  # Duplicate ID
            "2",        # Display all
            "3", "101", # Search existing
            "3", "999", # Search nonexistent
            "4", "101", "Alice M", "90", "90", "90", "90", "90",  # Update
            "6", "101", # Calculate results
            "5", "101", # Delete
            "2",        # Display empty after delete
            "7",        # Exit
        ]

        captured_output = io.StringIO()
        with patch("builtins.input", side_effect=simulated_inputs):
            with redirect_stdout(captured_output):
                cli_main.main()

        output = captured_output.getvalue()
        self.assertIn("Invalid choice. Please enter a number between 1 and 7.", output)
        self.assertIn("Input cannot be empty. Please try again.", output)
        self.assertIn("Mark must be between 0 and 100. Please try again.", output)
        self.assertIn("Invalid input. Please enter a numeric mark between 0 and 100.", output)
        self.assertIn("Student 'Alice' (ID: 101) added successfully!", output)
        self.assertIn("Error: Student ID '101' already exists.", output)
        self.assertIn("Student with ID '999' not found.", output)
        self.assertIn("Student with ID '101' updated successfully!", output)
        self.assertIn("Total Marks : 450 / 500", output)
        self.assertIn("Average     : 90.00", output)
        self.assertIn("Grade       : A", output)
        self.assertIn("Student with ID '101' deleted successfully!", output)
        self.assertIn("No student records found. The list is empty.", output)
        self.assertIn("Thank you for using the Student Management System. Goodbye!", output)


if __name__ == "__main__":
    unittest.main()
