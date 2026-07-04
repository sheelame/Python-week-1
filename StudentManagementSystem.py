"""
Student Record Management System
Data structure: dict where key = admission number (unique ID)
value = {"name": str, "marks": {"subject1": int, "subject2": int, ...}}
"""

PASS_MARK = 40  

students = {}

# ---------- GRADE HELPER ----------
def calculate_grade(average):
    """Convert average score to a letter grade."""
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "E"

def get_average(marks_dict):
    """Return average of all subject marks for a student."""
    if not marks_dict:
        return 0
    return sum(marks_dict.values()) / len(marks_dict)

# ---------- 1. ADD STUDENT RECORD ----------
def add_student():
    print("\n--- Add New Student ---")
    adm_no = input("Enter admission number: ").strip()

    if adm_no in students:
        print(f" A student with admission number '{adm_no}' already exists.")
        return

    name = input("Enter student name: ").strip()
    marks = {}
    print("Enter subject marks (type 'done' as subject name to finish):")
    while True:
        subject = input("  Subject name: ").strip()
        if subject.lower() == "done":
            break
        try:
            score = int(input(f"  Marks for {subject} (0-100): "))
            if not 0 <= score <= 100:
                print("  ❌ Marks must be between 0 and 100.")
                continue
        except ValueError:
            print("  ❌ Invalid number. Try again.")
            continue
        marks[subject.title()] = score

    students[adm_no] = {"name": name, "marks": marks}
    print(f"✅ Student '{name}' added successfully.")


# ---------- 2. VIEW ALL STUDENTS ----------
def view_all_students():
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return

    print(f"{'Adm No.':<10}{'Name':<20}{'Average':<10}{'Grade':<8}")
    print("-" * 48)

    for adm_no, info in students.items():
        avg = get_average(info["marks"])
        grade = calculate_grade(avg)
        print(f"{adm_no:<10}{info['name']:<20}{avg:<10.2f}{grade:<8}")


# ---------- 3. SEARCH STUDENT BY NAME ----------
def search_student():
    print("\n--- Search Student ---")
    query = input("Enter student name to search: ").strip().lower()

    matches = {adm: info for adm, info in students.items() if query in info["name"].lower()}

    if not matches:
        print(f"❌ No student found matching '{query}'.")
        return

    for adm_no, info in matches.items():
        avg = get_average(info["marks"])
        grade = calculate_grade(avg)
        print(f"\n Admission No: {adm_no}")
        print(f"   Name: {info['name']}")
        print(f"   Marks: {info['marks']}")
        print(f"   Average: {avg:.2f}  |  Grade: {grade}")


# ---------- 4. UPDATE STUDENT MARKS ----------
def update_marks():
    print("\n--- Update Student Marks ---")
    adm_no = input("Enter admission number: ").strip()

    if adm_no not in students:
        print(f"❌ No student found with admission number '{adm_no}'.")
        return

    student = students[adm_no]
    print(f"Student: {student['name']}")
    print(f"Current marks: {student['marks']}")

    subject = input("Enter subject to update/add: ").strip().title()
    try:
        score = int(input(f"Enter new marks for {subject} (0-100): "))
        if not 0 <= score <= 100:
            print("❌ Marks must be between 0 and 100.")
            return
    except ValueError:
        print("❌ Invalid number.")
        return

    student["marks"][subject] = score
    print(f" Marks for {subject} updated to {score}.")


# ---------- 5. DELETE STUDENT RECORD ----------
def delete_student():
    print("\n--- Delete Student Record ---")
    adm_no = input("Enter admission number to delete: ").strip()

    if adm_no in students:
        name = students[adm_no]["name"]
        confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
        if confirm == "y":
            students.pop(adm_no)
            print(f" Record for '{name}' deleted.")
        else:
            print("Deletion cancelled.")
    else:
        print(f"❌ No student found with admission number '{adm_no}'.")


# ---------- 6. CLASS STATISTICS ----------
def class_statistics():
    print("\n--- Class Statistics ---")
    if not students:
        print("No student records available.")
        return

    averages = {adm: get_average(info["marks"]) for adm, info in students.items()}

    class_average = sum(averages.values()) / len(averages)
    top_adm = max(averages, key=averages.get)
    bottom_adm = min(averages, key=averages.get)

    pass_count = sum(1 for avg in averages.values() if avg >= PASS_MARK)
    fail_count = len(averages) - pass_count

    # Grade distribution
    grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for avg in averages.values():
        grade_counts[calculate_grade(avg)] += 1

    print(f"Total Students:     {len(students)}")
    print(f"Class Average:      {class_average:.2f}")
    print(f"Top Student:        {students[top_adm]['name']} ({averages[top_adm]:.2f})")
    print(f"Bottom Student:     {students[bottom_adm]['name']} ({averages[bottom_adm]:.2f})")
    print(f"Passed (>= {PASS_MARK}):    {pass_count}")
    print(f"Failed (< {PASS_MARK}):     {fail_count}")

    print("\nGrade Distribution:")
    for grade, count in grade_counts.items():
        print(f"  {grade}: {'█' * count} ({count})")


# ---------- MENU ----------
def print_menu():
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Add Student Record")
    print("2. View All Students")
    print("3. Search Student by Name")
    print("4. Update Student Marks")
    print("5. Delete Student Record")
    print("6. Display Class Statistics")
    print("7. Exit")


def main():
    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            class_statistics()
        elif choice == "7":
            print("Exiting Student Record Management System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()