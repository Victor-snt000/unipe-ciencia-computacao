# Page 3
# 19. Read a number and say whether it is in one of the ranges:
#     - between 10 and 20
#     - between 30 and 40

number = float(input("Enter a number: "))

if 10 <= number <= 20 or 30 <= number <= 40:
    print("It is in one of the ranges")
else:
    print("It is in none of the ranges")
