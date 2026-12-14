# Page 3
# 17. Read a number and say whether it is a multiple of both 3 and 5.

number = int(input("Enter an integer: "))

if number % 3 == 0 and number % 5 == 0:
    print("It is a multiple of 3 and 5")
else:
    print("It is not a multiple of both 3 and 5")
