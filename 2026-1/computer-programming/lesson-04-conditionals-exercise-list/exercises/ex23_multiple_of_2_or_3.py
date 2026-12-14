# Page 4
# 23. Read a number and say whether it is a multiple of 2 or 3.

number = int(input("Enter an integer: "))

if number % 2 == 0 or number % 3 == 0:
    print("It is a multiple of 2 or 3")
else:
    print("It is a multiple of neither 2 nor 3")
