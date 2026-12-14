# Page 35
# Write a program that receives two numbers and performs the operations listed
# below, according to the user's choice;
#
#   CODE              OPERATION
#   1 or 2            Report the larger number
#   3 or 4            Report the smaller number
#   Other codes       Report a code error

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
code = int(input("Enter the code: "))

if code in (1, 2):
    print(f"Largest number: {max(a, b)}")
elif code in (3, 4):
    print(f"Smallest number: {min(a, b)}")
else:
    print("Error: invalid code")
