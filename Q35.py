# Assignment 4 - Question 35

def calculate(a, b):
    return a + b, a * b

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
total, product = calculate(x, y)
print("Sum:", total)
print("Product:", product)
