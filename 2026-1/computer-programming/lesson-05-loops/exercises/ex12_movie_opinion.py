# Page 30
# Each moviegoer at a cinema answered a questionnaire with their opinion of the
# film: excellent – 3, good – 2, fair – 1. Write a program that receives the
# opinion of 15 moviegoers, then calculates and shows:
#   - The number of people who answered excellent;
#   - The number of people who answered good;
#   - The number of people who answered fair;

counts = {3: 0, 2: 0, 1: 0}

for i in range(1, 16):
    opinion = int(input(f"Opinion of viewer {i} (3-excellent, 2-good, 1-fair): "))
    while opinion not in counts:
        opinion = int(input("Invalid option. Enter 3, 2 or 1: "))
    counts[opinion] += 1

print(f"Excellent: {counts[3]}")
print(f"Good: {counts[2]}")
print(f"Fair: {counts[1]}")
