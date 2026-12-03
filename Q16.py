# Assignment 4 - Question 16

def greatest(a, b, c):
    return max(a, b, c)

x = [float(input(f"Enter number {i}: ")) for i in range(1, 4)]
print("Greatest:", greatest(*x))
