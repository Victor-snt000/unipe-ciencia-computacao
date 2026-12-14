# Page 4
# Exercise 06 — Championship Scoreboard
# Read the names and scores of 5 teams using while. Store the names in one list
# and the scores in another list at the same position. At the end, show the
# full formatted scoreboard, the champion team (highest score) and the
# last-place team (lowest score).
#
# Hint: Use two parallel lists: teams[i] and points[i] always correspond to the
# same team. To find the champion, keep the index of the highest value.

COUNT = 5

teams = []
points = []
while len(teams) < COUNT:
    position = len(teams) + 1
    teams.append(input(f"Team {position} name: ").strip())
    points.append(int(input(f"Team {position} points: ")))

print("\n=== SCOREBOARD ===")
for i in range(COUNT):
    print(f"{teams[i]:<20} {points[i]:>3} pts")

champion_index = points.index(max(points))
last_place_index = points.index(min(points))
print(f"\nChampion: {teams[champion_index]} ({points[champion_index]} pts)")
print(f"Last place: {teams[last_place_index]} ({points[last_place_index]} pts)")
