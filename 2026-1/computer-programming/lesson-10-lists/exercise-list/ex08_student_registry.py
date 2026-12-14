# Page 5
# Exercise 08 (⭐ bonus) — Student Registry with Search and Removal
# Create a student registry system with a looping menu using while, with the
# options:
#   1 — Register student (no duplicates)
#   2 — List all students with numbering
#   3 — Search student (say whether they are on the list or not)
#   4 — Remove student (if they do not exist, show 'Student not found.')
#   0 — Exit (show the total number of registered students)

MENU = """
1 - Register student
2 - List students
3 - Search student
4 - Remove student
0 - Exit"""

students = []

option = None
while option != "0":
    print(MENU)
    option = input("Choose an option: ").strip()

    match option:
        case "1":
            name = input("Student name: ").strip()
            if name in students:
                print("Student already registered.")
            else:
                students.append(name)
                print(f"{name} registered successfully.")
        case "2":
            if not students:
                print("No students registered.")
            for position, name in enumerate(students, start=1):
                print(f"{position}. {name}")
        case "3":
            name = input("Student name: ").strip()
            if name in students:
                print(f"{name} is on the list.")
            else:
                print(f"{name} is not on the list.")
        case "4":
            name = input("Student name: ").strip()
            if name in students:
                students.remove(name)
                print(f"{name} removed.")
            else:
                print("Student not found.")
        case "0":
            print(f"Total students registered: {len(students)}")
        case _:
            print("Invalid option!")
