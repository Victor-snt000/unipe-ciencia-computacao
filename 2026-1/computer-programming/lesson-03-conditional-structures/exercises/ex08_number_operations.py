# Page 33
# Write a program that receives two numbers and performs the operations listed
# below, according to the user's choice;
#
#   CODE      OPERATION
#   1         Average of the numbers entered
#   2         Difference between the larger and the smaller number
#   3         Product of the numbers entered
#   4         Division of the first by the second

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
code = int(input("Operation (1-Average, 2-Difference, 3-Product, 4-Division): "))

match code:
    case 1:
        print(f"Average: {(a + b) / 2:.2f}")
    case 2:
        print(
            f"Difference between the larger and the smaller: {max(a, b) - min(a, b):.2f}"
        )
    case 3:
        print(f"Product: {a * b:.2f}")
    case 4:
        if b == 0:
            print("Error: division by zero")
        else:
            print(f"Division: {a / b:.2f}")
    case _:
        print("Invalid operation code")
