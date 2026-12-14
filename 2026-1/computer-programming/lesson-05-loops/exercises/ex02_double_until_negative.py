# Page 12
# Write a program that reads several positive numbers and prints the double of
# each one. When a negative number is typed, the algorithm must stop reading
# numbers.

number = float(input("Enter a number: "))
while number >= 0:
    print(f"Double: {number * 2}")
    number = float(input("Enter a number: "))
