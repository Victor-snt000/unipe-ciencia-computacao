# Page 14
# Write a program that repeats the following tasks, until the word 'no' is
# typed:
#   - Read the distance covered by an athlete;
#   - Read the time the athlete took to cover the distance;
#   - Calculate and show their average speed:
#       - Speed = distance / time;
#   - Ask the user whether they want to keep running the program
#     (the user will answer 'yes' or 'no');

keep_going = "yes"
while keep_going != "no":
    distance = float(input("Distance covered: "))
    time = float(input("Time taken: "))

    if time > 0:
        print(f"Average speed: {distance / time:.2f}")
    else:
        print("Error: the time must be greater than zero")

    keep_going = input("Do you want to continue? (yes/no): ").strip().lower()
