# Assignment 4 - Question 10

import math
number = float(input("Enter a positive number: "))
if number >= 0:
    print("Ceil:", math.ceil(number))
    print("Floor:", math.floor(number))
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not real for a negative number.")
