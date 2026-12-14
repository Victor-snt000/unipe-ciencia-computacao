# Page 4
# Exercise 07 — Removing Duplicates
# Read integers from the user using while until 0 is typed. Store them in a
# list, but do not allow duplicates: if the number is already in the list, show
# 'Number already registered!' and do not add it. At the end, show the list
# without duplicates and the total number of unique elements.
#
# Example run:
#   Enter (0 to exit): 5
#   Enter (0 to exit): 3
#   Enter (0 to exit): 5
#   Number already registered!
#   Enter (0 to exit): 0
#   List: [5, 3] | Total unique: 2

numbers = []

number = int(input("Enter (0 to exit): "))
while number != 0:
    if number in numbers:
        print("Number already registered!")
    else:
        numbers.append(number)
    number = int(input("Enter (0 to exit): "))

print(f"List: {numbers} | Total unique: {len(numbers)}")
