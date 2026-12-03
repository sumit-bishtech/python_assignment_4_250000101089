# Assignment 4 - Question 33

def largest(items):
    return max(items) if items else None

values = [int(x) for x in input("Enter numbers: ").split()]
print("Largest:", largest(values))
