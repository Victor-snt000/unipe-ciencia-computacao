# Page 2
# Exercise 05 — Largest, Smallest and Average
# Write a program that reads exactly 6 integers typed by the user, one at a
# time. At the end of the input, the program must show the largest value found,
# the smallest value found, and the arithmetic mean of the six numbers, with
# two decimal places.
#
# Hint: To compare the largest and the smallest, use an auxiliary variable
# initialized with the first number read and update it on each iteration using
# if.

COUNT = 6

first = int(input("Enter number 1: "))
largest = smallest = total = first

count = 1
while count < COUNT:
    number = int(input(f"Enter number {count + 1}: "))
    largest = max(largest, number)
    smallest = min(smallest, number)
    total += number
    count += 1

print(f"Largest: {largest}")
print(f"Smallest: {smallest}")
print(f"Average: {total / COUNT:.2f}")
