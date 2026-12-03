# Assignment 4 - Question 23

def average(numbers):
    return sum(numbers) / len(numbers) if numbers else None

values = [float(x) for x in input("Enter numbers: ").split()]
print("Average:", average(values))
