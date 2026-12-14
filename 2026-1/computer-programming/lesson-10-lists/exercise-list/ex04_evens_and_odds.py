# Page 3
# Exercise 04 — Filtering Evens and Odds
# Read 8 integers from the user using while and store them in a list. Then,
# create two separate lists: one with the even numbers and another with the odd
# ones. Show the three lists at the end.
#
# Example — Inputs: 1,2,3,4,5,6,7,8 | Output:
#   Full list: [1, 2, 3, 4, 5, 6, 7, 8]
#   Evens: [2, 4, 6, 8]
#   Odds:  [1, 3, 5, 7]

COUNT = 8

numbers = []
while len(numbers) < COUNT:
    numbers.append(int(input(f"Enter number {len(numbers) + 1}: ")))

evens = []
odds = []
for number in numbers:
    if number % 2 == 0:
        evens.append(number)
    else:
        odds.append(number)

print(f"Full list: {numbers}")
print(f"Evens: {evens}")
print(f"Odds:  {odds}")
