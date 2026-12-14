# Page 3
# Exercise 07 — Password Validation
# Create a password registration program. The system must ask the user to
# create a password and only accept it when it meets all the criteria below at
# the same time:
#   - Be more than 6 characters long.
#   - Not be equal to the forbidden sequence "123456".
#   - Not be equal to the forbidden sequence "abcdef".
#
# While the password does not meet all the criteria, the program must keep
# asking for a new attempt, telling the user which criterion was not met. When
# the password is valid, show the confirmation message.

MIN_LENGTH = 6
FORBIDDEN = ("123456", "abcdef")


def violated_criteria(password):
    violated = []
    if len(password) <= MIN_LENGTH:
        violated.append(f"The password must have more than {MIN_LENGTH} characters.")
    if password in FORBIDDEN:
        violated.append(f'The password cannot be "{password}" (forbidden sequence).')
    return violated


password = input("Create a password: ")
violated = violated_criteria(password)
while violated:
    print(*violated, sep="\n")
    password = input("Try again: ")
    violated = violated_criteria(password)

print("Password registered successfully!")
