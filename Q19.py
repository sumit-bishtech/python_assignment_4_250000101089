# Assignment 4 - Question 19

def is_palindrome(text):
    text = text.replace(" ", "").lower()
    return text == text[::-1]

value = input("Enter a string: ")
print("Palindrome" if is_palindrome(value) else "Not palindrome")
