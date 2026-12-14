# Page 24
# A football club wants to classify its athletes into categories. To do this,
# the club hired you to create a program that performs this task. Based on the
# club's category table, build a program that asks for an athlete's age and
# prints their category;
#   - From 05 to 10 years – Kids;
#   - From 11 to 15 years – Youth;
#   - From 16 to 20 years – Junior;
#   - From 21 to 25 years – Professional;

age = int(input("Enter the athlete's age: "))

if 5 <= age <= 10:
    category = "Kids"
elif 11 <= age <= 15:
    category = "Youth"
elif 16 <= age <= 20:
    category = "Junior"
elif 21 <= age <= 25:
    category = "Professional"
else:
    category = "No category (age outside the club's table)"

print(f"Category: {category}")
