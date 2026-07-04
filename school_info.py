# =========================================================
# Date: June 25, 2026
# =========================================================

"""
This is a multi-line comment.
This script acts as an information card for a student.
It loads a school logo using Python libraries and prints
the student's favorite subjects and Lecturer.
"""

from PIL import Image

school_name = "KCA University"  
lecturer_name = "Madam Chebet"         
favorite_subjects = ["English", "Physics", "Mathematics"]

try:
    logo = Image.open("KCAU_logo.png")  
    logo.show()
except FileNotFoundError:
    print("\n[Warning] Could not find 'KCAU_logo.png'.")
    print("Please make sure your image file is saved in the exact same folder as this script.")

print("\n" + "=" * 45)
print(f"      {school_name.upper()} INFO CARD      ")
print("=" * 45)
print(f" Python Lecturer: {lecturer_name}")
print("-" * 45)
print(" My Top 3 Favorite Subjects:")

for index, subject in enumerate(favorite_subjects, 1):
    print(f"  {index}. {subject}")

print("=" * 45)
print("The school logo opens in a separate window.")
print("=" * 45)