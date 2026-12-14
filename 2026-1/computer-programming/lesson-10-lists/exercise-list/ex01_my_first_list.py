# Page 1
# Exercise 01 — My First List
# Create a list with the names of 5 fruits directly in the code (without using
# input). Then, show each fruit numbered starting from 1, the total number of
# fruits, and the first and last fruit in the list.
#
# Expected output:
#   1. Apple
#   2. Banana
#   3. Orange
#   4. Grape
#   5. Mango
#   Total fruits: 5
#   First: Apple | Last: Mango

fruits = ["Apple", "Banana", "Orange", "Grape", "Mango"]

for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")

print(f"Total fruits: {len(fruits)}")
print(f"First: {fruits[0]} | Last: {fruits[-1]}")
