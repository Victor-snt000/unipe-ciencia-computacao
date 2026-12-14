# Page 2
# 8. Read a person's age and say whether they can vote.

MIN_VOTING_AGE = 16  # voting is optional from age 16

age = int(input("Enter the age: "))

if age >= MIN_VOTING_AGE:
    print("Can vote")
else:
    print("Cannot vote")
