# Exercise list (.txt) — Exercise 4 (Python Lists; the txt says "5 of 5", probably a mistake by the professor)
# Satisfaction Survey
# A company ran a satisfaction survey with its customers. Each customer rated
# the service with a grade: 1 (poor), 2 (fair), 3 (good) or 4 (excellent). Write
# a program that reads the ratings of 10 customers into a list and calculates
# and shows: the number of customers who rated poor, fair, good and excellent,
# the average rating with 2 decimal places, the percentage of satisfied
# customers (rating 3 or 4) and the percentage of dissatisfied customers
# (rating 1 or 2), and an overall classification: if the average is greater
# than or equal to 3.0 show "Service approved!", otherwise "Service needs
# improvement!".
#
# Example output:
#   Poor: 1 (10%)
#   Fair: 2 (20%)
#   Good: 4 (40%)
#   Excellent: 3 (30%)
#   Average: 3.00
#   Satisfied: 70%
#   Dissatisfied: 30%
#   Service approved!

CUSTOMERS = 10
RATINGS = {1: "Poor", 2: "Fair", 3: "Good", 4: "Excellent"}

ratings = []
while len(ratings) < CUSTOMERS:
    rating = int(
        input(
            f"Customer {len(ratings) + 1}'s rating (1-poor, 2-fair, 3-good, 4-excellent): "
        )
    )
    if rating in RATINGS:
        ratings.append(rating)
    else:
        print("Invalid rating! Enter a value from 1 to 4.")

for rating, label in RATINGS.items():
    quantity = ratings.count(rating)
    print(f"{label}: {quantity} ({quantity / CUSTOMERS * 100:.0f}%)")

average = sum(ratings) / CUSTOMERS
satisfied = ratings.count(3) + ratings.count(4)
dissatisfied = ratings.count(1) + ratings.count(2)

print(f"Average: {average:.2f}")
print(f"Satisfied: {satisfied / CUSTOMERS * 100:.0f}%")
print(f"Dissatisfied: {dissatisfied / CUSTOMERS * 100:.0f}%")
print("Service approved!" if average >= 3.0 else "Service needs improvement!")
