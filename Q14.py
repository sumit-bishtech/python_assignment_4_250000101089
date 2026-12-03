# Assignment 4 - Question 14

def square_cube(number):
    return number ** 2, number ** 3

n = float(input("Enter a number: "))
square, cube = square_cube(n)
print("Square:", square)
print("Cube:", cube)
