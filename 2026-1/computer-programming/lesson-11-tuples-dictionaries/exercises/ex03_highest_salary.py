# Page 14 (slides) — Exercise 2
# Write a program that reads the name and salary of 3 employees and stores them
# in a dictionary. At the end, show the employee with the highest salary.

COUNT = 3

employees = {}
while len(employees) < COUNT:
    name = input(f"Employee {len(employees) + 1} name: ").strip()
    if name in employees:
        print("This employee has already been registered.")
        continue
    employees[name] = float(input("Salary: R$ "))

# max() compares the (name, salary) pairs by salary (position 1 of each pair)
highest_paid, highest_salary = max(employees.items(), key=lambda pair: pair[1])
print(f"Highest salary: {highest_paid} - R$ {highest_salary:.2f}")
