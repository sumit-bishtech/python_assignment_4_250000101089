# Assignment 4 - Question 24

def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in "aeiou")

value = input("Enter a string: ")
print("Vowels:", count_vowels(value))
