# Page 16
# Write a program that receives several positive numbers (as long as the number
# 0 is not typed). It must show the largest number entered;

largest = None

number = float(input("Enter a positive number (0 to exit): "))
while number != 0:
    if largest is None or number > largest:
        largest = number
    number = float(input("Enter a positive number (0 to exit): "))

if largest is None:
    print("No number was entered")
else:
    print(f"Largest number entered: {largest}")
