# Page 13
# Write a program that receives a student's three grades, calculates the final
# average, and says whether the student passed or failed (if the average is
# greater than 5, the student passes);

MIN_AVERAGE = 5

grades = [float(input(f"Enter grade {i}: ")) for i in range(1, 4)]
average = sum(grades) / len(grades)

status = "passed" if average > MIN_AVERAGE else "failed"
print(f"Final average: {average:.2f} - Student {status}")
