# Assignment 4 - Question 49

# Create a student marks module and use it.
from pathlib import Path
code = """def total_marks(marks):
    return sum(marks)
def average_marks(marks):
    return sum(marks) / len(marks) if marks else 0
"""
Path("student_marks.py").write_text(code, encoding="utf-8")
import student_marks
marks = [float(input(f"Enter subject {i} marks: ")) for i in range(1, 6)]
print("Total:", student_marks.total_marks(marks))
print("Average:", student_marks.average_marks(marks))
