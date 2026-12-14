# Page 17
# Write a program that reads the age of several people (as long as the user
# types positive values). Then, the algorithm must show the number of teenagers
# (from 12 to 17 years old);

teenagers = 0

age = int(input("Enter the age: "))
while age > 0:
    if 12 <= age <= 17:
        teenagers += 1
    age = int(input("Enter the age: "))

print(f"Number of teenagers: {teenagers}")
