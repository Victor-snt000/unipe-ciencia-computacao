# ruff: noqa: PLR1730
# Page 2
# Exercise 03 — Largest and Smallest in the List
# Create a list with 6 integers read from the user using while. After filling
# the list, find and show the largest and the smallest value without using the
# max() and min() functions — do the comparison manually with if.
#
# Hint: Initialize largest = list[0] and smallest = list[0] before the
# comparison loop.

COUNT = 6

numbers = []
while len(numbers) < COUNT:
    numbers.append(int(input(f"Enter number {len(numbers) + 1}: ")))

largest = smallest = numbers[0]
for number in numbers:
    if number > largest:
        largest = number
    if number < smallest:
        smallest = number

print(f"List: {numbers}")
print(f"Largest: {largest}")
print(f"Smallest: {smallest}")
