# Question 1
# A gym chain wants to automate the classification of its members based on BMI
# (Body Mass Index). The chain's nutritionist provided the reference table
# below so that the system can issue a personalized message for each
# assessment.
#
#   CLASSIFICATION TABLE — BMI
#   - BMI below 18.5 → show "Underweight"
#   - BMI between 18.5 and 24.9 → show "Normal weight"
#   - BMI between 25.0 and 29.9 → show "Overweight"
#   - BMI equal to or above 30.0 → show "Obesity"
#
# Write a Python program that receives a variable bmi with a numeric value and
# shows the corresponding classification using if, elif and else. Use the value
# bmi = 22.3 to test.
# Expected output: Normal weight

bmi = 22.3

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal weight")
elif bmi < 30:
    print("Overweight")
else:
    print("Obesity")
