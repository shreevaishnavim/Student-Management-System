"""Student node definition for the Student Management System."""


class StudentNode:
    """Represents a single student record as a node in a singly linked list."""

    def __init__(self, student_id, name, marks):
        """Initialize a student node with validated ID, name, and 5 marks."""
        if student_id is None or (isinstance(student_id, str) and not student_id.strip()):
            raise ValueError("Student ID cannot be empty.")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name must be a non-empty string.")

        self._validate_marks(marks)

        self.student_id = student_id.strip() if isinstance(student_id, str) else student_id
        self.name = name.strip()
        # Store a copy of the 5 subject marks list
        self.marks = list(marks)
        # Pointer to the next StudentNode in the linked list
        self.next = None

    @staticmethod
    def _validate_marks(marks):
        """Ensure marks is a list of exactly 5 numbers between 0 and 100."""
        if not isinstance(marks, list) or len(marks) != 5:
            raise ValueError("Marks must be a list of exactly 5 subject marks.")

        for mark in marks:
            if isinstance(mark, bool) or not isinstance(mark, (int, float)):
                raise ValueError("Each mark must be a number between 0 and 100.")
            if not (0 <= mark <= 100):
                raise ValueError("Each mark must be between 0 and 100.")

    def calculate_total(self):
        """Return the sum of all five subject marks."""
        return sum(self.marks)

    def calculate_average(self):
        """Return the average of the five subject marks."""
        return self.calculate_total() / len(self.marks)

    def calculate_grade(self):
        """Return the letter grade based on the student's average marks."""
        average = self.calculate_average()
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def __str__(self):
        """Return a readable summary of the student record."""
        total = self.calculate_total()
        average = self.calculate_average()
        grade = self.calculate_grade()
        return (
            f"ID: {self.student_id} | Name: {self.name} | "
            f"Marks: {self.marks} | Total: {total} | "
            f"Average: {average:.2f} | Grade: {grade}"
        )
