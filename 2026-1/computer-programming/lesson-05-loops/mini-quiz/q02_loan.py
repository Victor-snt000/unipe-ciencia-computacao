# Question 2
# A digital bank grants automatic loans only to customers who meet two criteria
# at the same time: having a credit score greater than 700 and having a monthly
# income above R$ 3,000.00. If the customer does not meet both conditions at
# the same time, the system must refuse the request and direct them to seek
# help from a manager.
#
# Write a Python program with the variables score and income and use the and
# operator to check whether the loan will be approved. Test with score = 750
# and income = 2800.00.
# Expected output: Loan denied. See a manager.
#
# Hint: even if the score is high, an income below the limit is enough to deny
# the request. Think about how and behaves when one of the conditions is false.
# (Answer: and is only true if both conditions are true; one false condition is
# enough to make the whole expression false.)

score = 750
income = 2800.00

if score > 700 and income > 3000:
    print("Loan approved.")
else:
    print("Loan denied. See a manager.")
