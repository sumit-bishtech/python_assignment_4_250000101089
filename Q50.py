# Assignment 4 - Question 50

# Create a package with two modules and import functions from both.
from pathlib import Path
package = Path("student_package")
package.mkdir(exist_ok=True)
(package / "__init__.py").write_text("", encoding="utf-8")
(package / "addition.py").write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
(package / "multiplication.py").write_text("def multiply(a, b):\n    return a * b\n", encoding="utf-8")
from student_package.addition import add
from student_package.multiplication import multiply
print("Addition:", add(10, 5))
print("Multiplication:", multiply(10, 5))
