# Page 28
# Write a program that reads the answer of 15 users to the following question:
# "Do you like beets? Enter 1 for YES and 2 for NO". After collecting each
# user's answer, the algorithm must show the number of answers for each
# option;

yes_count = 0
no_count = 0

for _ in range(15):
    answer = int(input("Do you like beets? Enter 1 for YES and 2 for NO: "))
    while answer not in (1, 2):
        answer = int(input("Invalid option. Enter 1 for YES and 2 for NO: "))

    if answer == 1:
        yes_count += 1
    else:
        no_count += 1

print(f"Answered YES: {yes_count}")
print(f"Answered NO: {no_count}")
