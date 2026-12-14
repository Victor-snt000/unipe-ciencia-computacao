# Pages 2 and 3
# Exercise 03 — Access Control with Attempts
# Implement a simple login system. The correct user is "student" and the correct
# password is "python2024". The program must allow at most 3 login attempts.
#
#   - On each wrong attempt, tell the user how many attempts remain.
#   - If the user types the correct name BUT the wrong password, show
#     "Incorrect password."
#   - If they type the wrong name, show "User not found."
#   - If they get it right, show "Access granted! Welcome." and finish.
#   - After 3 unsuccessful attempts, show
#     "Access blocked. Try again later."
#
# Example run:
#   User: student
#   Password: 12345
#   Incorrect password. Attempts remaining: 2
#   User: student
#   Password: python2024
#   Access granted! Welcome.
#
# Hint: Use an attempt counter variable and while to repeat the login block.

CORRECT_USER = "student"
CORRECT_PASSWORD = "python2024"
MAX_ATTEMPTS = 3

attempts = 0
while attempts < MAX_ATTEMPTS:
    user = input("User: ")
    password = input("Password: ")

    if user == CORRECT_USER and password == CORRECT_PASSWORD:
        print("Access granted! Welcome.")
        break

    attempts += 1
    reason = (
        "Incorrect password." if user == CORRECT_USER else "User not found."
    )
    print(f"{reason} Attempts remaining: {MAX_ATTEMPTS - attempts}")
else:
    print("Access blocked. Try again later.")
