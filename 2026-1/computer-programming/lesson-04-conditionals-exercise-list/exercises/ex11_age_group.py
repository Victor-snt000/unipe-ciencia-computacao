# Page 2
# 11. Read a person's age and classify it as:
#     - Child (up to 12 years)
#     - Teenager (13 to 17 years)
#     - Adult (18 years or more)

age = int(input("Enter the age: "))

if age <= 12:
    print("Child")
elif age <= 17:
    print("Teenager")
else:
    print("Adult")
