# ruff: noqa: PLR1730
# Exercise list (.txt) — Exercise 5 (Tuples)
# Temperature Analysis
# Create a tuple with the temperatures recorded over the 7 days of a week (fixed
# values in the code, without using input). Then, go through the tuple using
# for and calculate and show: the highest temperature of the week without using
# max(), the lowest temperature of the week without using min(), the average of
# the temperatures with 2 decimal places, the number of days with a temperature
# above the average and the number of days with a temperature below the
# average. Remember: tuples are immutable — you cannot change the values, only
# read them.
#
# Example output:
#   Largest: 35.0 | Smallest: 22.5 | Average: 28.64 |
#   Days above average: 3 | Days below average: 4

temperatures = (30.0, 32.5, 25.0, 22.5, 35.0, 28.0, 27.5)

largest = smallest = temperatures[0]
total = 0
for temperature in temperatures:
    if temperature > largest:
        largest = temperature
    if temperature < smallest:
        smallest = temperature
    total += temperature

average = total / len(temperatures)

above = 0
below = 0
for temperature in temperatures:
    if temperature > average:
        above += 1
    elif temperature < average:
        below += 1

print(f"Largest: {largest} | Smallest: {smallest} | Average: {average:.2f}")
print(f"Days above average: {above} | Days below average: {below}")
