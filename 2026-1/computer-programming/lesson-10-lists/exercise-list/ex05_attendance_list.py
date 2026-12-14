# Page 3
# Exercise 05 — Attendance List
# Create an attendance list program. The user types student names using while
# until typing 'end'. The program stores the names in a list and at the end
# shows the full list, the total number of students, and checks whether a
# specific name (read from the user) is in the list.
#
# Example run:
#   Enter the name (or 'end'): Ana
#   Enter the name (or 'end'): João
#   Enter the name (or 'end'): end
#   Present: ['Ana', 'João']
#   Total: 2 students
#   Check attendance of: João
#   João is present! ✓

present = []

name = input("Enter the name (or 'end'): ").strip()
while name.lower() != "end":
    present.append(name)
    name = input("Enter the name (or 'end'): ").strip()

total = len(present)
print(f"Present: {present}")
print(f"Total: {total} {'student' if total == 1 else 'students'}")

searched = input("Check attendance of: ").strip()
if searched in present:
    print(f"{searched} is present! ✓")
else:
    print(f"{searched} is not present.")
