# Page 1
# 3. Read two numbers and show which one is the larger.

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

if a > b:
    print(f"The larger is {a}")
elif b > a:
    print(f"The larger is {b}")
else:
    print("The numbers are equal")
