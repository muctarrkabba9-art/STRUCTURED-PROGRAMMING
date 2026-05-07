
# PROG103 Assignment 1
# System: Student Record Management System
# SDG Alignment: SDG 4 - Quality Education
# ==============================================================================

# Constants
PASSING_SCORE = 50
MAX_SCORE = 100
MIN_SCORE = 0


def calculate_grade(score):
    """
    Determines the letter grade based on the numeric score.
    Demonstrates Decision Structures (if, elif, else).
    """
    if score >= 80:
        return 'A'
    elif score >= 70:
        return 'B'
    elif score >= 60:
        return 'C'
    elif score >= PASSING_SCORE:
        return 'D'
    else:
        return 'F'


def determine_status(score):
    """
    Determines if the student passed or failed.
    """
    if score >= PASSING_SCORE:
        return "Pass"
    else:
        return "Fail"


def add_student_record(records):
    """
    Prompts the user to input student details and adds them to the records list.
    Demonstrates Input, Data Types, and Data Validation.
    """
    print("\n--- Add New Student Record ---")

    # Input: Student ID (String)
    student_id = input("Enter Student ID: ")

    # Input: Student Name (String)
    student_name = input("Enter Student Name: ")

    # Input and Validation for Score
    score = -1.0  # Initialize with an invalid score
    while score < MIN_SCORE or score > MAX_SCORE:
        try:
            # Input & Data Types (Float)
            score_input = input(f"Enter Student Score ({MIN_SCORE}-{MAX_SCORE}): ")
            score = float(score_input)

            if score < MIN_SCORE or score > MAX_SCORE:
                print(f"Error: Score must be between {MIN_SCORE} and {MAX_SCORE}.")
        except ValueError:
            print("Error: Invalid input. Please enter a numerical value.")
            score = -1.0  # Reset to ensure loop continues

    # Calculate grade and status
    grade = calculate_grade(score)
    status = determine_status(score)

    # Store data using a dictionary (Data Types)
    student_data = {
        'id': student_id,
        'name': student_name,
        'score': score,
        'grade': grade,
        'status': status
    }

    records.append(student_data)
    print("\nRecord added successfully!")


def display_records(records):
    """
    Displays all stored student records in a formatted table.
    Demonstrates Output and Iteration (for loop).
    """
    if not records:
        print("\nNo records to display.")
        return

    print("\n" + "=" * 65)
    print(f"{'ID':<10} | {'Name':<20} | {'Score':<6} | {'Grade':<5} | {'Status':<6}")
    print("=" * 65)

    # Iteration (for loop)
    for student in records:
        print(
            f"{student['id']:<10} | {student['name']:<20} | {student['score']:<6.2f} | {student['grade']:<5} | {student['status']:<6}")

    print("=" * 65)


def main():
    """
    The main menu and execution loop of the program.
    Demonstrates Iteration (while loop) and Decision Structures (if, elif, else).
    """
    # Variable to store all student records (List of Dictionaries)
    student_records = []
    running = True

    print("Welcome to the Student Record Management System!")
    print("Aligned with SDG 4: Quality Education")

    # Iteration (while loop) for main menu
    while running:
        print("\n--- Main Menu ---")
        print("1. Add Student Record")
        print("2. Display All Records")
        print("3. Exit")

        # Input for menu choice
        choice = input("Please select an option (1-3): ")

        # Decision Structures for menu routing
        if choice == '1':
            add_student_record(student_records)
        elif choice == '2':
            display_records(student_records)
        elif choice == '3':
            print("Thank you for using the Student Record Management System. Goodbye!")
            running = False
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


# Entry point of the script
if __name__ == "__main__":
    main()

