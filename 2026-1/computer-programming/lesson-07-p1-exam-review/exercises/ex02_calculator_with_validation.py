# Page 2
# Exercise 02 — Calculator with Validation
# Create a simple calculator. The program must read two real numbers (float) and
# a mathematical operator (+, -, *, /). Then, perform the operation and show
# the result formatted with two decimal places.
#
# Mandatory rules:
#   - If the operator typed is not +, -, * or /, show "Invalid operator!"
#   - If the operation is a division and the second number is zero, show
#     "Error: division by zero!"
#   - Otherwise, show the result in the format: "Result: X.XX"
#
# Example 1 — Input: 10 / 2 | Output: Result: 5.00
# Example 2 — Input: 8 / 0  | Output: Error: division by zero!

from operator import add, mul, sub, truediv

OPERATIONS = {"+": add, "-": sub, "*": mul, "/": truediv}

a = float(input("First number: "))
operator_symbol = input("Operator (+, -, *, /): ").strip()
b = float(input("Second number: "))

if operator_symbol not in OPERATIONS:
    print("Invalid operator!")
elif operator_symbol == "/" and b == 0:
    print("Error: division by zero!")
else:
    print(f"Result: {OPERATIONS[operator_symbol](a, b):.2f}")
