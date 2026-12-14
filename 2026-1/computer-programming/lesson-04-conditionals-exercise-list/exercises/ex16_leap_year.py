# Page 3
# 16. Read a year and say whether it is a leap year.
#     Consider that a leap year is divisible by 4.

year = int(input("Enter a year: "))

print("Leap year" if year % 4 == 0 else "Not a leap year")
