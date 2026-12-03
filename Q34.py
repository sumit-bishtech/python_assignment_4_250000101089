# Assignment 4 - Question 34

def count_case(text):
    upper = sum(1 for ch in text if ch.isupper())
    lower = sum(1 for ch in text if ch.islower())
    return upper, lower

value = input("Enter text: ")
print("Uppercase, lowercase:", count_case(value))
