# Assignment 4 - Question 08

import math
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
gcd = math.gcd(a, b)
lcm = abs(a * b) // gcd if gcd else 0
print("GCD:", gcd)
print("LCM:", lcm)
