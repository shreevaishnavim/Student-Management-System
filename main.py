"""Menu-driven CLI for the Student Management System."""

from linkedlist import StudentLinkedList


def display_menu():
    """Print the main application menu."""
    print("\n========================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("========================================\n")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Student Results")
    print("7. Exit")


def get_non_empty_input(prompt):
    """Prompt the user until a non-empty value is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_five_marks():
    """Prompt the user for five valid subject marks between 0 and 100."""
    marks = []
    for subject_num in range(1, 6):
        while True:
            raw_mark = input(f"Enter mark for Subject {subject_num} (0-100): ").strip()
            try:
                mark = float(raw_mark)
                if not (0 <= mark <= 100):
                    print("Mark must be between 0 and 100. Please try again.")
                    continue
                # Store whole numbers as int for cleaner display
                marks.append(int(mark) if mark.is_integer() else mark)
                break
            except ValueError:
                print("Invalid input. Please enter a numeric mark between 0 and 100.")
    return marks


def main():
    """Run the menu-driven Student Management System."""
    # Create the singly linked list that stores all student records
    student_list = StudentLinkedList()

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            # Add a new student to the end of the linked list
            student_id = get_non_empty_input("Enter Student ID: ")
            name = get_non_empty_input("Enter Student Name: ")
            marks = get_five_marks()
            try:
                student_list.add_student(student_id, name, marks)
                print(f"Student '{name}' (ID: {student_id}) added successfully!")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            # Display all student records currently in the linked list
            print("\n--- All Student Records ---")
            student_list.display_students()

        elif choice == "3":
            # Search for a student by ID and print full details if found
            student_id = get_non_empty_input("Enter Student ID to search: ")
            student = student_list.search_student(student_id)
            if student is not None:
                print("\n--- Student Found ---")
                print(student)
            else:
                print(f"Student with ID '{student_id}' not found.")

        elif choice == "4":
            # Update an existing student's name and five subject marks
            student_id = get_non_empty_input("Enter Student ID to update: ")
            new_name = get_non_empty_input("Enter new Student Name: ")
            print("Enter five new subject marks:")
            new_marks = get_five_marks()
            try:
                if student_list.update_student(student_id, new_name, new_marks):
                    print(f"Student with ID '{student_id}' updated successfully!")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "5":
            # Delete a student record by ID
            student_id = get_non_empty_input("Enter Student ID to delete: ")
            if student_list.delete_student(student_id):
                print(f"Student with ID '{student_id}' deleted successfully!")

        elif choice == "6":
            # Calculate and display total, average, and grade for a student
            student_id = get_non_empty_input("Enter Student ID to calculate results: ")
            student = student_list.search_student(student_id)
            if student is not None:
                total = student.calculate_total()
                average = student.calculate_average()
                grade = student.calculate_grade()
                print(f"\n--- Results for {student.name} (ID: {student.student_id}) ---")
                print(f"Total Marks : {total} / 500")
                print(f"Average     : {average:.2f}")
                print(f"Grade       : {grade}")
            else:
                print(f"Student with ID '{student_id}' not found.")

        elif choice == "7":
            # Exit the application
            print("Thank you for using the Student Management System. Goodbye!")
            break

        else:
            # Handle invalid menu selections
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
