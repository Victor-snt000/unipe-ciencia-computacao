# Page 27
# Write a program that reads 10 numbers, calculates and shows:
#   - The triple of each number;
#   - The message "It is positive" if the number entered is positive, or
#     "It is negative" if it is negative;

for _ in range(10):
    number = float(input("Enter a number: "))

    print(f"Triple: {number * 3}")
    if number > 0:
        print("It is positive")
    elif number < 0:
        print("It is negative")
    else:
        print("It is zero")
