# Page 4
# Exercise 05 — Class Grade Analyzer
# Write a program that reads a class's grades. The user says how many students
# are in the class and then types each one's grade (from 0 to 10). At the end,
# the program must show:
#
#   - The class average with two decimal places.
#   - The highest grade recorded.
#   - The lowest grade recorded.
#   - The number of students who passed (grade >= 7.0).
#   - The number of students in remedial (grade >= 5.0 and < 7.0).
#   - The number of students who failed (grade < 5.0).
#   - If the class average is >= 7.0, show "Class performing well!". Otherwise,
#     "Class needs attention."
#
# Hint: Use accumulator variables for the sum, highest and lowest. Update them
# on each iteration of the while.

quantity = int(input("Number of students: "))
while quantity <= 0:
    quantity = int(input("The class must have at least 1 student: "))

total = 0.0
largest = None
smallest = None
passed = remedial = failed = 0

count = 0
while count < quantity:
    grade = float(input(f"Student {count + 1}'s grade: "))
    while not 0 <= grade <= 10:
        grade = float(input("Invalid grade! Enter a value from 0 to 10: "))

    total += grade
    largest = grade if largest is None else max(largest, grade)
    smallest = grade if smallest is None else min(smallest, grade)

    if grade >= 7:
        passed += 1
    elif grade >= 5:
        remedial += 1
    else:
        failed += 1
    count += 1

average = total / quantity

print(f"Class average: {average:.2f}")
print(f"Highest grade: {largest}")
print(f"Lowest grade: {smallest}")
print(f"Passed: {passed}")
print(f"In remedial: {remedial}")
print(f"Failed: {failed}")
print("Class performing well!" if average >= 7 else "Class needs attention.")
