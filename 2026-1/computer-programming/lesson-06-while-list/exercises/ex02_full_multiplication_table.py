# Page 1
# Exercise 02 — Full Multiplication Table
# Develop a program that reads an integer given by the user and shows, in an
# organized way, that number's multiplication table from 1 to 10. Each line of
# the table must be printed in the format: X × N = result.
#
# Example:
#   Input: 7
#   Output:
#     7 x 1 = 7
#     7 x 2 = 14
#     ...
#     7 x 10 = 70

number = int(input("Enter an integer: "))

multiplier = 1
while multiplier <= 10:
    print(f"{number} x {multiplier} = {number * multiplier}")
    multiplier += 1
