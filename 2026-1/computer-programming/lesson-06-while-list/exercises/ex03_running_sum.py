# Pages 1 and 2
# Exercise 03 — Running Sum
# Create a program that asks the user how many numbers they want to add (value
# N). Then, read N integer values one by one and, at the end, show the total
# sum of all the numbers entered.
#
# Example:
#   Input: N = 4 | Numbers: 10, 5, 3, 8
#   Output: The total sum is: 26

n = int(input("How many numbers do you want to add? "))

total = 0
count = 0
while count < n:
    total += int(input(f"Enter number {count + 1}: "))
    count += 1

print(f"The total sum is: {total}")
