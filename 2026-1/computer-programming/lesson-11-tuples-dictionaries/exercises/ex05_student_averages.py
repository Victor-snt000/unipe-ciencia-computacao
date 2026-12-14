# Page 14 (slides) — Exercise 4
# Read the name and the 3 grades of 4 students. Store each student as a
# dictionary inside a list. Show each student's average and the overall class
# average.

STUDENT_COUNT = 4
GRADE_COUNT = 3

students = []
for number in range(1, STUDENT_COUNT + 1):
    name = input(f"Student {number} name: ").strip()
    grades = [
        float(input(f"  Grade {i} of {name}: ")) for i in range(1, GRADE_COUNT + 1)
    ]
    students.append({"name": name, "grades": grades})

sum_of_averages = 0
for student in students:
    average = sum(student["grades"]) / len(student["grades"])
    sum_of_averages += average
    print(f"{student['name']}: average {average:.2f}")

print(f"Overall class average: {sum_of_averages / len(students):.2f}")
