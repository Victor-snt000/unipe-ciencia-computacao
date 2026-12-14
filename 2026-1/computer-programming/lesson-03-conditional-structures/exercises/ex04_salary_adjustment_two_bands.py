# Page 16
# Write a program that calculates and shows an employee's adjusted salary.
# The raise percentage is in the table below;
#
#   SALARY                PERCENTAGE
#   Up to R$ 300.00       35%
#   Above R$ 300.00       15%

salary = float(input("Enter the salary: R$ "))

percentage = 0.35 if salary <= 300 else 0.15

print(f"Adjusted salary: R$ {salary * (1 + percentage):.2f}")
