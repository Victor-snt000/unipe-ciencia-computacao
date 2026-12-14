# Exercise list (.txt) — Exercise 2 (Python Lists)
# Candidate Voting
# In an election with 3 candidates, each voter votes by typing 1, 2 or 3. Write
# a program that reads the votes of 8 voters into a list and, at the end,
# calculates and shows: the number of votes for each candidate, the candidate
# with the most votes (winner) and the percentage of votes for each candidate
# relative to the total.
#
# Example output:
#   Candidate 1: 3 votes (37.5%)
#   Candidate 2: 2 votes (25.0%)
#   Candidate 3: 3 votes (37.5%)
#   Tie between candidate 1 and 3

VOTERS = 8
CANDIDATES = (1, 2, 3)

votes = []
while len(votes) < VOTERS:
    vote = int(input(f"Voter {len(votes) + 1}'s vote (1, 2 or 3): "))
    if vote in CANDIDATES:
        votes.append(vote)
    else:
        print("Invalid vote! Enter 1, 2 or 3.")

counts = [votes.count(candidate) for candidate in CANDIDATES]

for candidate, quantity in zip(CANDIDATES, counts, strict=True):
    percentage = quantity / len(votes) * 100
    unit = "vote" if quantity == 1 else "votes"
    print(f"Candidate {candidate}: {quantity} {unit} ({percentage:.1f}%)")

most_votes = max(counts)
winners = [
    str(c)
    for c, quantity in zip(CANDIDATES, counts, strict=True)
    if quantity == most_votes
]

if len(winners) == 1:
    print(f"Winner: candidate {winners[0]}")
else:
    *others, last = winners
    print(f"Tie between candidate {', '.join(others)} and {last}")
