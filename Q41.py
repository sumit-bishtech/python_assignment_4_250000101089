# Assignment 4 - Question 41

# This program creates and imports a small user-defined module.
from pathlib import Path
module_code = "def square(n):\n    return n * n\n"
Path("square_module.py").write_text(module_code, encoding="utf-8")
import square_module
number = float(input("Enter a number: "))
print("Square:", square_module.square(number))
