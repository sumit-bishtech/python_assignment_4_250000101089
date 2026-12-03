# Assignment 4 - Question 38

value = "Global value"

def show():
    value = "Local value"
    print("Inside function:", value)

show()
print("Outside function:", value)
