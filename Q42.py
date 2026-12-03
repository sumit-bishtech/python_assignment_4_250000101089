# Assignment 4 - Question 42

# Create a module with four arithmetic functions, then import it.
from pathlib import Path
code = """def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b if b != 0 else 'Cannot divide by zero'
"""
Path("arithmetic_module.py").write_text(code, encoding="utf-8")
import arithmetic_module as calc
a = float(input("First number: "))
b = float(input("Second number: "))
print(calc.add(a, b), calc.subtract(a, b), calc.multiply(a, b), calc.divide(a, b))
