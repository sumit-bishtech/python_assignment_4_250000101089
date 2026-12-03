# Assignment 4 - Question 20

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result

value = input("Enter a string: ")
print("Reversed:", reverse_string(value))
