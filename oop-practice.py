"""
student_oop_practice.py

This script practices:
- Creating a Python class (Student)
- Using objects and methods
- Working with lists, dictionaries, sets, and tuples
- Basic regular expressions (bonus)
- Simple aggregation logic

Run this file with:  python student_oop_practice.py
"""

import re  # Import the 're' module to use regular expressions for email validation (Bonus Part)


# =========================
# Part 1: Class Definition
# =========================

class Student:
    """
    The Student class represents a single student with:
    - name (string)
    - email (string)
    - grades (list of integers)
    It also contains methods to manipulate and display this data.
    """

    def __init__(self, name, email, grades=None):
        """
        The constructor method is called when you create a new Student object.

        :param name: The student's name (string)
        :param email: The student's email (string)
        :param grades: Optional list of integer grades. If not provided, we use an empty list.
        """
        self.name = name                   # Store the student's name on the object
        self.email = email                 # Store the student's email on the object

        # If no grades list is passed in, use an empty list by default
        # We use 'grades is None' to avoid using a mutable default in the function definition.
        if grades is None:
            self.grades = []
        else:
            self.grades = grades

    def add_grade(self, grade):
        """
        Adds a grade (integer) to the student's grades list.

        :param grade: The grade to add (integer)
        """
        self.grades.append(grade)  # Append the new grade to the list of existing grades

    def average_grade(self):
        """
        Calculates and returns the average of all grades.

        :return: The average grade as a float. If no grades, returns 0.0.
        """
        if not self.grades:  # If the grades list is empty
            return 0.0       # Avoid division by zero, just return 0.0

        total = sum(self.grades)           # Sum up all grades
        count = len(self.grades)           # Count how many grades we have
        average = total / count            # Compute the average
        return average                     # Return the average to the caller

    def display_info(self):
        """
        Prints the student's information:
        - Name
        - Email
        - Grades
        - Average grade
        """
        print("===================================")
        print(f"Student Name : {self.name}")
        print(f"Student Email: {self.email}")
        print(f"Grades       : {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")  # Print average with 2 decimal places

    def grades_tuple(self):
        """
        Returns the grades as a tuple instead of a list.

        :return: A tuple containing all grades.
        """
        return tuple(self.grades)  # Convert list to tuple and return it


# ==================================
# Helper function (Bonus - Regex)
# ==================================

def is_valid_email(email):
    """
    Uses a regular expression (regex) to validate that an email
    follows the format: name@domain.com

    This is a simple pattern and not a full RFC-compliant email validator,
    but it's good enough for this exercise.

    :param email: The email string to validate.
    :return: True if the email matches the pattern, False otherwise.
    """
    # Regex pattern:
    # ^            -> start of string
    # [a-zA-Z0-9._]+  -> one or more letters, numbers, dots, or underscores for the name
    # @            -> literal @ symbol
    # [a-zA-Z0-9.-]+ -> one or more letters, numbers, dots, or hyphens for the domain
    # \.           -> literal dot before the extension
    # [a-zA-Z]{2,} -> extension with at least 2 letters (com, org, io, etc.)
    # $            -> end of string
    pattern = r"^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    # re.match checks if the pattern matches at the start of the string
    match = re.match(pattern, email)
    return match is not None  # True if pattern matched, otherwise False


# ==========================================
# Part 3: Dictionary & Set Integration
# ==========================================

def get_student_by_email(email, student_dict):
    """
    Safely retrieves a Student object from the dictionary using .get().

    :param email: The email to look up.
    :param student_dict: The dictionary mapping email -> Student object.
    :return: The Student object if found, else None.
    """
    # .get() returns the value if key exists, otherwise returns None (or a default)
    return student_dict.get(email)


# =========================
# Main Script Logic
# =========================

def main():
    """
    The main function controls the flow of the program.
    It creates Student objects, manipulates them, and prints results.
    """

    # =========================
    # Part 2: Working with Objects
    # =========================

    # Create 3 student objects with different names, emails, and initial grades
    student1 = Student(
        name="Alice Johnson",
        email="alice.johnson@example.com",
        grades=[88, 92, 79]
    )

    student2 = Student(
        name="Brandon Lee",
        email="brandon.lee@example.com",
        grades=[95, 85, 91]
    )

    student3 = Student(
        name="Carlos Rivera",
        email="carlos.rivera@example.com",
        grades=[72, 80, 89]
    )

    # Put all students in a list so we can loop over them easily
    students = [student1, student2, student3]

    # Add 2 new grades to each student using the add_grade method
    # (You can choose any integers you like as extra grades)
    student1.add_grade(90)
    student1.add_grade(84)

    student2.add_grade(99)
    student2.add_grade(87)

    student3.add_grade(93)
    student3.add_grade(76)

    print("=== Part 2: Student Info and Average Grades ===")
    for s in students:
        # Use the display_info method to show each student's data
        s.display_info()
        print()  # Blank line for better readability

    # ==================================
    # Part 3: Dictionary & Set Integration
    # ==================================

    # Create a dictionary that maps each student's email to their Student object
    student_dict = {
        student1.email: student1,
        student2.email: student2,
        student3.email: student3,
    }

    print("=== Part 3: Dictionary Lookup and Unique Grades Set ===")

    # Demonstrate get_student_by_email using a valid email
    email_to_lookup = "brandon.lee@example.com"
    found_student = get_student_by_email(email_to_lookup, student_dict)

    if found_student is not None:
        print(f"Found student by email '{email_to_lookup}': {found_student.name}")
    else:
        print(f"No student found with email '{email_to_lookup}'")

    # Demonstrate get_student_by_email using an invalid email
    invalid_email = "does.not.exist@example.com"
    missing_student = get_student_by_email(invalid_email, student_dict)

    if missing_student is not None:
        print(f"Found student by email '{invalid_email}': {missing_student.name}")
    else:
        print(f"No student found with email '{invalid_email}' (safe .get() returned None)")

    # Create a set of all unique grades across all students and print it
    all_unique_grades = set()  # Empty set to start with

    # Loop through each student and update the set with their grades
    for s in students:
        all_unique_grades.update(s.grades)  # .update() adds all elements from the iterable

    print(f"All unique grades from all students: {all_unique_grades}")
    print()

    # =====================
    # Part 4: Tuple Practice
    # =====================

    print("=== Part 4: Tuple Practice and Immutability Demo ===")

    # Take the grades from the first student as a tuple
    grades_as_tuple = student1.grades_tuple()
    print(f"{student1.name}'s grades as a tuple: {grades_as_tuple}")

    # Demonstrate that tuples are immutable by trying to change a value
    try:
        # This line should raise a TypeError because tuples do not support item assignment
        grades_as_tuple[0] = 100  # type: ignore
    except TypeError as e:
        # We catch the exception and print a friendly message instead of crashing
        print("Tuples are immutable! You cannot change their elements.")
        print(f"Error message from Python: {e}")
    print()

    # =====================
    # Part 5: List Operations
    # =====================

    print("=== Part 5: List Operations on Grades ===")

    for s in students:
        print(f"Working on student: {s.name}")

        # Remove the last grade using .pop(), but only if there is at least one grade
        if s.grades:
            removed_grade = s.grades.pop()  # .pop() removes and returns the last item
            print(f"  Removed last grade: {removed_grade}")
        else:
            print("  No grades to remove.")

        # Access and print the first and last grade, if they exist
        if len(s.grades) >= 1:
            first_grade = s.grades[0]        # First item in the list
            last_grade = s.grades[-1]        # Last item in the list
            print(f"  First grade now: {first_grade}")
            print(f"  Last grade now : {last_grade}")
        else:
            print("  Not enough grades to show first and last.")

        # Print the number of grades using len()
        print(f"  Number of grades remaining: {len(s.grades)}")
        print()  # Blank line for readability

    # =====================
    # Part 6: Bonus Section
    # =====================

    print("=== Part 6 (Bonus): Email Validation and High Grade Count ===")

    # Validate each student's email with regex
    for s in students:
        if is_valid_email(s.email):
            print(f"Email '{s.email}' for {s.name} is VALID.")
        else:
            print(f"Email '{s.email}' for {s.name} is INVALID.")

    # Count how many grades are above 90 across all students
    high_grade_count = 0  # Start counter at zero

    for s in students:
        for grade in s.grades:
            if grade > 90:
                high_grade_count += 1

    print(f"Total number of grades above 90 (after pops): {high_grade_count}")


# Standard Python pattern: only run main() if this file is executed directly
if __name__ == "__main__":
    main()
