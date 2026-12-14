# Page 2
# Exercise 04 — Even or Odd in Sequence
# Write a program that reads a positive integer N and goes through all the
# numbers from 1 to N. For each number, the program must say whether it is even
# or odd. At the end, it must also show the total number of even numbers and
# the total number of odd numbers found in the range.
#
# Example:
#   Input: 6
#   Output:
#     1 → odd
#     2 → even
#     3 → odd
#     4 → even
#     5 → odd
#     6 → even
#     Total evens: 3 | Total odds: 3

n = int(input("Enter a positive integer: "))

evens = 0
odds = 0

number = 1
while number <= n:
    if number % 2 == 0:
        print(f"{number} → even")
        evens += 1
    else:
        print(f"{number} → odd")
        odds += 1
    number += 1

print(f"Total evens: {evens} | Total odds: {odds}")
