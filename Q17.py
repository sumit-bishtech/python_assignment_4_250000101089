# Assignment 4 - Question 17

def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

number = int(input("Enter a non-negative integer: "))
print("Factorial:", factorial(number))
