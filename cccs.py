import csv

with open('students.csv', 'w', newline='') as f:
    writer = csv.writer(f)

    # Header
    writer.writerow(['Name', 'Course', 'Marks', 'Grade'])

    # Student records
    writer.writerow(['Brian', 'Python', 85, 'A'])
    writer.writerow(['Mary', 'Python', 92, 'A'])
    writer.writerow(['Kevin', 'Django', 71, 'A'])

print("CSV file created successfully!")