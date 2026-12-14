# Page 43
# Write an algorithm that reads an employee's salary, then calculates and shows
# the new salary, knowing that it received a 25% raise;

RAISE = 0.25

salary = float(input("Enter the salary: R$ "))

print(f"New salary: R$ {salary * (1 + RAISE):.2f}")
