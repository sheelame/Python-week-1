# Grade points let us compare grades like A > B > C easily
GRADE_POINTS = {"A": 5, "B": 4, "C": 3, "D": 2, "E": 1}

# Minimum grade required per course
COURSE_REQUIREMENTS = {
    "medicine": "A",
    "law": "A",
    "engineering": "B",
    "Computer Science": "B",
    "Education": "C",
    "arts": "D",
}

def check_admission(grade, course):
    """
    Compare student's grade against the course's minimum requirement.
    Returns (decision, message).
    """
    grade = grade.upper().strip()
    course = course.lower().strip()

    if grade not in GRADE_POINTS:
        return False, "❌ Invalid grade entered. Use A, B, C, D, or E."

    if course not in COURSE_REQUIREMENTS:
        return False, f"❌ Course '{course}' not found in our system."

    required_grade = COURSE_REQUIREMENTS[course]
    student_points = GRADE_POINTS[grade]
    required_points = GRADE_POINTS[required_grade]

    if student_points >= required_points:
        return True, f"✅ Admitted to {course.title()}! (Required: {required_grade}, Got: {grade})"
    else:
        return False, f"❌ Not admitted to {course.title()}. Required: {required_grade}, Got: {grade}"

def main():
    print("=== University Admission System ===")
    print("Available courses:", ", ".join(c.title() for c in COURSE_REQUIREMENTS))
    
    grade = input("\nEnter your KCSE grade (A-E): ")
    course = input("Enter your course choice: ")

    decision, message = check_admission(grade, course)
    print(f"\n{message}")

if __name__ == "__main__":
    main()