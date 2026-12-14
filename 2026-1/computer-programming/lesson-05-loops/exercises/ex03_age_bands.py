# Page 13
# Write a program that reads the age of several people, until a negative age is
# typed. The algorithm must calculate and show the number of people in each age
# band shown in the table below:
#
#   AGE BAND    AGE
#   1st         <= 15 years
#   2nd         Above 15 years

up_to_15 = 0
above_15 = 0

age = int(input("Enter the age: "))
while age >= 0:
    if age <= 15:
        up_to_15 += 1
    else:
        above_15 += 1
    age = int(input("Enter the age: "))

print(f"1st band (up to 15 years): {up_to_15} person(s)")
print(f"2nd band (above 15 years): {above_15} person(s)")
