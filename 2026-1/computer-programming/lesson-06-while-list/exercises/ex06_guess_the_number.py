# Pages 2 and 3
# Exercise 06 — Game: Guess the Number
# Implement an interactive game in which the program internally picks the secret
# number 42 (fixed in the code, without using a random draw). The user must try
# to guess that number by typing their guesses. On each wrong attempt, the
# program must say whether the guess was higher or lower than the secret
# number. The game ends only when the user gets it right, and at the end it
# must show how many attempts were needed.
#
# Example output:
#   Try to guess the secret number!
#   Your guess: 20 → Too low!
#   Your guess: 60 → Too high!
#   Your guess: 42 → Congratulations! You got it in 3 attempts!

SECRET = 42

print("Try to guess the secret number!")

attempts = 1
guess = int(input("Your guess: "))
while guess != SECRET:
    print("Too low!" if guess < SECRET else "Too high!")
    attempts += 1
    guess = int(input("Your guess: "))

plural = "attempt" if attempts == 1 else "attempts"
print(f"Congratulations! You got it in {attempts} {plural}!")
