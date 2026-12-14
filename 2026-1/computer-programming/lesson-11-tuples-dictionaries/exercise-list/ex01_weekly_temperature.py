# Exercise list (.txt) — Exercise 1 (Python Lists)
# Weekly Temperature
# Write a program that reads the temperatures recorded over 7 days of the week
# into a list. After reading, go through the list and show only the days on
# which the temperature was above 30°C, giving the day number and the
# temperature. At the end, also show the week's average temperature with 2
# decimal places.
#
# Example output:
#   Day 2: 32.5°C (above 30)
#   Day 5: 35.0°C (above 30)
#   Weekly average: 28.64°C

DAYS = 7
LIMIT = 30

temperatures = [
    float(input(f"Temperature of day {day}: ")) for day in range(1, DAYS + 1)
]

for day, temperature in enumerate(temperatures, start=1):
    if temperature > LIMIT:
        print(f"Day {day}: {temperature:.1f}°C (above {LIMIT})")

print(f"Weekly average: {sum(temperatures) / len(temperatures):.2f}°C")
