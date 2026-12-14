# Page 13 (slides) — Proposed Exercise: Student Registration
# Write a program that reads a student's data and stores it in a dictionary with
# the keys 'name', 'age', 'grade1', 'grade2'. Then, calculate the average of the
# grades, add it to the dictionary with the key 'average' and show:
#   - All the student's data by going through the dictionary with for and .items()
#   - The status: Passed (>= 7), Remedial (>= 5), Failed (< 5)

student = {
    "name": input("Name: ").strip(),
    "age": int(input("Age: ")),
    "grade1": float(input("Grade 1: ")),
    "grade2": float(input("Grade 2: ")),
}
student["average"] = (student["grade1"] + student["grade2"]) / 2

for key, value in student.items():
    print(f"{key}: {value}")

if student["average"] >= 7:
    print("Passed")
elif student["average"] >= 5:
    print("Remedial")
else:
    print("Failed")
