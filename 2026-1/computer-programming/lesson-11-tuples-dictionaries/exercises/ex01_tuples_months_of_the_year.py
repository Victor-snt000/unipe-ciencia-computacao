# Page 6 (slides)
# Exercise — Tuples
#   1. Create a tuple with the months of the year (12 elements).
#   2. Show the first and last month using indexes.
#   3. Show the months of the second semester using slicing.
#   4. Count how many times the letter 'o' appears in the month 'october'.
#   5. Create a tuple with a person's name, age and city;
#      unpack it into three variables and show each one.

# 1
months = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

# 2
print(f"First month: {months[0]}")
print(f"Last month: {months[-1]}")

# 3
print(f"Second semester: {months[6:]}")

# 4
october = months[9]
print(
    f"The letter 'o' appears {october.lower().count('o')} times in '{october.lower()}'"
)

# 5
person = ("Ana", 21, "João Pessoa")
name, age, city = person
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
