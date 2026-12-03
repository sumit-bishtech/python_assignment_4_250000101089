# Assignment 4 - Question 22

def largest(items):
    if not items:
        return None
    result = items[0]
    for item in items[1:]:
        if item > result:
            result = item
    return result

values = [int(x) for x in input("Enter numbers: ").split()]
print("Largest:", largest(values))
