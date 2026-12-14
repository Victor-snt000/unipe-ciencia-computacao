# Pages 4 and 5
# Exercise 06 (⭐ bonus) — Game: Guess the Number with Smart Hints
# Implement a complete game. The secret number is 73 (fixed in the code). The
# player has at most 5 attempts to guess it.
#
#   - On each attempt, say whether the guess was higher or lower than the secret.
#   - If the guess is within 5 units of the secret number (above or below),
#     show "Hot! Very close!"
#   - If it is between 6 and 20 units away, show "Warm..."
#   - If the difference is greater than 20, show "Cold! Very far."
#   - If they get it right, show "Congratulations! You got it in X attempt(s)!"
#     and finish.
#   - If the 5 attempts run out, show "Game over! The number was 73."
#   - At the end (win or loss), show the total number of attempts used.
#
# Example run (excerpt):
#   Attempt 1: 50
#   Cold! Very far. The number is higher.
#   Attempt 2: 70
#   Hot! Very close! The number is higher.
#   Attempt 3: 73
#   Congratulations! You got it in 3 attempt(s)!
#   Total attempts used: 3
#
# Hint: To calculate the difference, use abs(guess - secret). abs() returns the
# absolute value (always positive).

SECRET = 73
MAX_ATTEMPTS = 5

attempts = 0
while attempts < MAX_ATTEMPTS:
    attempts += 1
    guess = int(input(f"Attempt {attempts}: "))

    if guess == SECRET:
        print(f"Congratulations! You got it in {attempts} attempt(s)!")
        break

    difference = abs(guess - SECRET)
    if difference <= 5:
        hint = "Hot! Very close!"
    elif difference <= 20:
        hint = "Warm..."
    else:
        hint = "Cold! Very far."

    direction = "higher" if guess < SECRET else "lower"
    print(f"{hint} The number is {direction}.")
else:
    print(f"Game over! The number was {SECRET}.")

print(f"Total attempts used: {attempts}")
