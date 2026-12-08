"""Singly linked list implementation for managing student records."""

from student import StudentNode


class StudentLinkedList:
    """Manages student records using a manually implemented singly linked list."""

    def __init__(self):
        """Initialize an empty linked list with head set to None."""
        self.head = None

    def add_student(self, student_id, name, marks):
        """Create a new StudentNode and insert it at the end of the linked list."""
        # Prevent duplicate student IDs
        if self.search_student(student_id) is not None:
            raise ValueError(f"Student ID '{student_id}' already exists.")

        # StudentNode validates that marks contains 5 numbers between 0 and 100
        new_student = StudentNode(student_id, name, marks)

        # If the list is empty, the new student becomes the head
        if self.head is None:
            self.head = new_student
            return new_student

        # Otherwise, walk to the last node and link the new student at the end
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_student
        return new_student

    def display_students(self):
        """Display all student records from head to tail."""
        if self.head is None:
            print("No student records found. The list is empty.")
            return

        current = self.head
        while current is not None:
            print(current)
            current = current.next

    def search_student(self, student_id):
        """Search for a student by ID and return the StudentNode, or None if not found."""
        # Normalize string IDs so whitespace does not cause mismatches
        target_id = student_id.strip() if isinstance(student_id, str) else student_id

        current = self.head
        while current is not None:
            if current.student_id == target_id:
                return current
            current = current.next
        return None

    def update_student(self, student_id, new_name, new_marks):
        """Update an existing student's name and marks while preserving the node."""
        student = self.search_student(student_id)
        if student is None:
            print(f"Student with ID '{student_id}' not found.")
            return False

        # Validate new values before modifying the existing node
        if not isinstance(new_name, str) or not new_name.strip():
            raise ValueError("Student name must be a non-empty string.")
        StudentNode._validate_marks(new_marks)

        # Update attributes in place so student.next stays unchanged
        student.name = new_name.strip()
        student.marks = list(new_marks)
        return True

    def delete_student(self, student_id):
        """Delete a student node by ID from the singly linked list."""
        if self.head is None:
            print("Cannot delete: the student list is empty.")
            return False

        target_id = student_id.strip() if isinstance(student_id, str) else student_id

        # Case 1: Deleting the head (first node)
        if self.head.student_id == target_id:
            self.head = self.head.next
            return True

        # Case 2 & 3: Deleting a middle or last node
        previous = self.head
        current = self.head.next
        while current is not None:
            if current.student_id == target_id:
                # Bypass current so previous points directly to current.next
                previous.next = current.next
                return True
            previous = current
            current = current.next

        print(f"Student with ID '{student_id}' not found.")
        return False
