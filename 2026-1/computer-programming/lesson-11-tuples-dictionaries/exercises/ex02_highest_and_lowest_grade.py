# ruff: noqa: PLR1730
# Page 14 (slides) — Exercise 1
# Create a tuple with the grades of 5 subjects. Show the highest and the lowest
# grade without using max() and min(), using for to go through the tuple.

grades = (7.5, 9.0, 6.0, 8.5, 5.5)

largest = smallest = grades[0]
for grade in grades:
    if grade > largest:
        largest = grade
    if grade < smallest:
        smallest = grade

print(f"Grades: {grades}")
print(f"Highest grade: {largest}")
print(f"Lowest grade: {smallest}")
