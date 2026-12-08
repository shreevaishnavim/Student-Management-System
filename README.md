# Student Management System

## 1. Project Introduction

The **Student Management System** is a beginner-friendly, menu-driven Python console application that manages student academic records using Object-Oriented Programming (OOP) and a manually implemented **Singly Linked List**. Rather than storing student records in Python's built-in `list` or `dict`, each student is represented as a node (`StudentNode`) linked dynamically to the next student through object references (`next` pointers).

---

## 2. Problem Statement

Many introductory student record programs rely directly on Python's built-in lists or dictionaries, which hides how dynamic data structures actually store, link, traverse, and remove records in memory. The goal of this project is to build a clean, practical Student Management System where all record storage and manipulation—insertion, traversal, search, in-place update, and deletion—are implemented manually using a Singly Linked List.

---

## 3. Project Objectives

- Represent each student record as an object containing Student ID, Student Name, five subject marks, and a `next` reference.
- Implement a Singly Linked List manually without using Python lists or dictionaries to store student records (a Python list is used only to hold the five subject marks of a single student).
- Enforce data integrity by preventing duplicate Student IDs and validating that every student has exactly five marks between `0` and `100`.
- Compute each student's total marks, average marks, and letter grade (`A`, `B`, `C`, `D`, `F`).
- Provide an intuitive CLI menu for adding, viewing, searching, updating, deleting, and calculating student results.
- Verify correctness through an automated `unittest` suite.

---

## 4. Technologies Used

- **Python 3** (standard library only: `unittest`, `io`, `contextlib`)
- **Object-Oriented Programming (OOP)** (`StudentNode` and `StudentLinkedList` classes)
- **Data Structure**: Manually implemented Singly Linked List

---

## 5. Features

- **Add Student**: Insert a new student record at the end of the linked list with duplicate-ID prevention and mark validation (`0`–`100` for 5 subjects).
- **Display All Students**: Traverse the linked list from `head` to tail and display each student's ID, name, 5 marks, total, average, and grade.
- **Search Student**: Locate a student record by Student ID and display full details.
- **Update Student**: Update an existing student's name and 5 subject marks in place while preserving the node and its `next` pointer.
- **Delete Student**: Remove a student by ID, safely handling an empty list, the first node (`head`), a middle node, or the last node.
- **Calculate Student Results**: Compute and display total marks (out of 500), average score, and letter grade:
  - `90–100`: `A`
  - `80–89`: `B`
  - `70–79`: `C`
  - `60–69`: `D`
  - `Below 60`: `F`
- **Input & Error Handling**: Handles invalid menu selections, empty inputs, non-numeric or out-of-range marks, and missing Student IDs without crashing.

---

## 6. Project Folder Structure

```text
Student_Management_System/
│
├── student.py      # StudentNode class (record data, mark validation, total/average/grade)
├── linkedlist.py   # StudentLinkedList class (manual singly linked list operations)
├── main.py         # Menu-driven CLI application
├── test.py         # Unit and integration tests using unittest
└── README.md       # Project documentation
```

---

## 7. Explanation of Singly Linked List

A **Singly Linked List** is a linear data structure made up of individual **nodes** connected in one direction. Unlike a Python list (which stores elements in contiguous memory), a linked list connects nodes using references:

```text
head ──▶ [101 | Alice | next] ──▶ [102 | Bob | next] ──▶ [103 | Charlie | next] ──▶ None
```

- Each node holds data (the student's ID, name, and 5 marks) plus a `next` pointer to the following node.
- Traversal always starts at `head` and follows `.next` until reaching `None` (the end of the list).

---

## 8. Explanation of `head` and `next` Pointers

- **`head`**: A reference stored on `StudentLinkedList` pointing to the **first** `StudentNode` in the list. When the list is empty, `self.head` is `None`.
- **`next`**: A reference stored on each `StudentNode` pointing to the **next** `StudentNode` in sequence. For the last node in the list, `node.next` is `None`.

How pointers change in key operations:
- **Insert at end (`add_student`)**: Walk until `current.next is None`, then set `current.next = new_student`.
- **Delete head (`delete_student`)**: Reassign `self.head = self.head.next`.
- **Delete middle or last (`delete_student`)**: Track `previous` and `current`, then bypass `current` with `previous.next = current.next`.

---

## 9. Explanation of Each Python File

| File | Purpose |
| :--- | :--- |
| `student.py` | Defines `StudentNode` with `student_id`, `name`, `marks` (list of 5 marks), and `next`. Validates IDs, names, and marks (`0–100`), and implements `calculate_total()`, `calculate_average()`, `calculate_grade()`, and `__str__()`. |
| `linkedlist.py` | Defines `StudentLinkedList` initialized with `self.head = None`. Implements `add_student()`, `display_students()`, `search_student()`, `update_student()`, and `delete_student()` using manual node traversal and pointer updates. |
| `main.py` | Provides the interactive 7-option CLI menu (`display_menu()`, `get_non_empty_input()`, `get_five_marks()`, `main()`) that connects user input to `StudentLinkedList` and `StudentNode`. |
| `test.py` | Contains `unittest` test cases (`TestStudentNode`, `TestStudentLinkedList`, `TestCLIApplication`) covering all node calculations, linked-list operations, edge cases, and CLI options. |

---

## 10. How to Install Python and Run the Project

### Installing Python
1. Download Python 3 from [python.org/downloads](https://www.python.org/downloads/).
2. Run the installer (on Windows, check **"Add python.exe to PATH"** before clicking **Install Now**).
3. Verify the installation in your terminal or PowerShell:
   ```bash
   python --version
   ```

### Running the Application
1. Open a terminal in the `Student_Management_System` folder:
   ```bash
   cd path/to/Student_Management_System
   ```
2. Run `main.py`:
   ```bash
   python main.py
   ```

---

## 11. Example Application Output

```text
========================================
       STUDENT MANAGEMENT SYSTEM
========================================

1. Add Student
2. Display All Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Student Results
7. Exit

Enter your choice (1-7): 1
Enter Student ID: 101
Enter Student Name: Alice
Enter mark for Subject 1 (0-100): 95
Enter mark for Subject 2 (0-100): 92
Enter mark for Subject 3 (0-100): 90
Enter mark for Subject 4 (0-100): 94
Enter mark for Subject 5 (0-100): 89
Student 'Alice' (ID: 101) added successfully!

Enter your choice (1-7): 2

--- All Student Records ---
ID: 101 | Name: Alice | Marks: [95, 92, 90, 94, 89] | Total: 460 | Average: 92.00 | Grade: A

Enter your choice (1-7): 6
Enter Student ID to calculate results: 101

--- Results for Alice (ID: 101) ---
Total Marks : 460 / 500
Average     : 92.00
Grade       : A

Enter your choice (1-7): 7
Thank you for using the Student Management System. Goodbye!
```

---

## 12. Testing Instructions

Run the complete `unittest` suite from inside the `Student_Management_System` directory:

```bash
python -m unittest test.py -v
```

You can also run `test.py` directly:

```bash
python test.py
```

---

## 13. Time and Space Complexity of Linked-List Operations

Let $n$ be the number of student nodes in `StudentLinkedList`:

| Operation | Time Complexity | Space Complexity | Notes |
| :--- | :--- | :--- | :--- |
| `add_student` | $O(n)$ | $O(1)$ | Checks for duplicate IDs and traverses to the tail to append the new node. |
| `display_students` | $O(n)$ | $O(1)$ | Visits every node once from `head` to `None`. |
| `search_student` | $O(n)$ | $O(1)$ | Traverses nodes sequentially until `student_id` matches or reaches `None`. |
| `update_student` | $O(n)$ | $O(1)$ | Searches for the node in $O(n)$ time and updates `name` and `marks` in place. |
| `delete_student` | $O(n)$ | $O(1)$ | $O(1)$ when deleting `head`; $O(n)$ when traversing to a middle or last node. |

Overall storage space for $n$ student records is $O(n)$.

---

## 14. Future Enhancements

- Persist student records to a file (such as JSON or CSV) while reconstructing the Singly Linked List on startup.
- Maintain a `tail` pointer on `StudentLinkedList` to make tail insertion $O(1)$ once uniqueness is checked.
- Add sorting options (e.g., by Student ID, name, or average score) using linked-list merge sort.
- Support configurable subject names and custom subject counts.
