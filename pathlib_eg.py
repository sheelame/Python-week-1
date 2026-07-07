from pathlib import Path

# Create a folder (no error if it already exists)
base = Path("student_data")
base.mkdir(exist_ok=True)

# Build path with /
file_path = base / "records.csv"

# Check if the file exists
if file_path.exists():
    content = file_path.read_text()
    print("File already exists.")
    print(content)
else:
    file_path.write_text("Name,Marks\n")
    print("File created successfully!")

# List all .txt files in the current folder
print("\nText files in the current folder:")
for f in Path(".").glob("*.txt"):
    print(f.name, f.stat().st_size, "bytes")

# Read the students.csv file
print("\nContents of students.csv:")
data = Path("students.csv").read_text(encoding="utf-8")
print(data)