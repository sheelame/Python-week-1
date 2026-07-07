import csv

with open('students.csv', 'r') as f:
    reader = csv.reader(f)

    header = next(reader)

    for row in reader:
        name, course, marks, grade = row
        print(f"{name:<15} {course:<10} {marks:>6} {grade:>6}")