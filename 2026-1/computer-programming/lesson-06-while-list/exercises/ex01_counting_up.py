# Page 1
# Exercise 01 — Counting Up
# Write a program that asks the user for a positive integer N. Then, the program
# must show all the numbers from 1 to N, one per line, with a message formatted
# as in the example below.
#
# Example:
#   Input: 5
#   Output:
#     Number 1
#     Number 2
#     Number 3
#     Number 4
#     Number 5
#     End of the count!

n = int(input("Enter a positive integer: "))

number = 1
while number <= n:
    print(f"Number {number}")
    number += 1

print("End of the count!")
