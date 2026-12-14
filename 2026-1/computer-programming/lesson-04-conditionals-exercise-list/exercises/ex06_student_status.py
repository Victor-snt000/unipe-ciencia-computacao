# Pages 1 and 2
# 6. Read a student's grade and say their status:
#    - Passed (grade ≥ 7)
#    - Remedial (grade ≥ 5 and < 7)
#    - Failed (grade < 5)

grade = float(input("Enter the student's grade: "))

if grade >= 7:
    print("Passed")
elif grade >= 5:
    print("Remedial")
else:
    print("Failed")
