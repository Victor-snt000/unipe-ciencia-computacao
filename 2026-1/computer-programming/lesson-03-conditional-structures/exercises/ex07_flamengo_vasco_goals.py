# Page 32
# Write a program that reads the number of goals scored by Flamengo and the
# number of goals scored by Vasco. Write the name of the winning team. If there
# is no winner, write DRAW;

flamengo_goals = int(input("Flamengo goals: "))
vasco_goals = int(input("Vasco goals: "))

if flamengo_goals > vasco_goals:
    print("Flamengo")
elif vasco_goals > flamengo_goals:
    print("Vasco")
else:
    print("DRAW")
