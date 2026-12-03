# Assignment 4 - Question 25

def string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count

value = input("Enter a string: ")
print("Length:", string_length(value))
