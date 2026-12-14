# Page 34
# Write a program that calculates and shows an employee's adjusted salary.
# The raise percentage is in the table below;
#
#   SALARY                                           PERCENTAGE
#   Below R$ 300.00                                  45%
#   Between R$ 300.00 and R$ 600.00 (inclusive)      25%
#   Above R$ 600.00                                  15%

salary = float(input("Enter the salary: R$ "))

if salary < 300:
    percentage = 0.45
elif salary <= 600:
    percentage = 0.25
else:
    percentage = 0.15

print(f"Adjusted salary: R$ {salary * (1 + percentage):.2f}")
