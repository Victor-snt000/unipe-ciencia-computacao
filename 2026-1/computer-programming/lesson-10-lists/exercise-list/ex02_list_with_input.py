# Page 2
# Exercise 02 — Building a List with Input
# Write a program that reads 5 integers from the user using while and stores
# them in a list. At the end, show all the elements of the list and the sum of
# all the values.
#
# Hint: Create the empty list with numbers = [] before the while and use
# .append() to add each number read.
#
# Example — Inputs: 4, 7, 2, 9, 1 | Output:
#   Numbers entered: [4, 7, 2, 9, 1]
#   Total sum: 23

COUNT = 5

numbers = []
while len(numbers) < COUNT:
    numbers.append(int(input(f"Enter number {len(numbers) + 1}: ")))

print(f"Numbers entered: {numbers}")
print(f"Total sum: {sum(numbers)}")
