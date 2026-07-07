"""
Persistent Student Logger 

"""

import csv
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.csv")
FIELDNAMES = ["id", "name", "course"]


def load_students():
    """Load student records from the CSV file. Returns a list of dicts."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def save_students(students):
    """Save the full list of student records back to the CSV file."""
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(students)


def add_student(students):
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    course = input("Enter course: ").strip()

    if any(s["id"] == student_id for s in students):
        print(f"A student with ID '{student_id}' already exists. Not added.")
        return

    students.append({"id": student_id, "name": name, "course": course})
    save_students(students)
    print(f"Added student '{name}' (ID: {student_id}).")


def view_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n--- Student Records ---")
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']}")
    print("------------------------\n")


def search_by_name(students):
    """Search for students whose name contains the given text (case-insensitive)."""
    query = input("Enter name (or part of name) to search: ").strip().lower()
    results = [s for s in students if query in s["name"].lower()]

    if not results:
        print(f"No students found matching '{query}'.")
        return

    print(f"\n--- Search Results for '{query}' ---")
    for s in results:
        print(f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']}")
    print("--------------------------------------\n")
    return results


def delete_student(students):
    """Delete a student record by ID."""
    student_id = input("Enter the ID of the student to delete: ").strip()
    for s in students:
        if s["id"] == student_id:
            confirm = input(f"Delete '{s['name']}' (ID: {student_id})? (y/n): ").strip().lower()
            if confirm == "y":
                students.remove(s)
                save_students(students)
                print(f"Deleted student ID '{student_id}'.")
            else:
                print("Deletion cancelled.")
            return
    print(f"No student found with ID '{student_id}'.")


def print_menu():
    print("""
==== Persistent Student Logger  ====
1. Add student
2. View all students
3. Search by name
4. Delete student
5. Exit
===========================================""")


def main():
    students = load_students()
    print(f"Loaded {len(students)} existing record(s) from '{DATA_FILE}'.")

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_by_name(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Goodbye! Your data has been saved.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()