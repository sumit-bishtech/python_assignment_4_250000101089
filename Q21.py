# Assignment 4 - Question 21

def digit_sum(number):
    number = abs(number)
    total = 0
    while number:
        total += number % 10
        number //= 10
    return total

n = int(input("Enter an integer: "))
print("Sum of digits:", digit_sum(n))
