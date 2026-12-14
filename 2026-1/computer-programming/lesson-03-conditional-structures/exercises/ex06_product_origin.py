# Page 25
# Write a program that reads a product's origin code and shows its region of
# origin. The region follows the table below:
#
#   Origin code    Region
#   1 or 2         South
#   3 or 4         Southeast
#   5 or 6         North
#   7 or 8         Northeast
#   9 or 10        Central-West

REGIONS = {
    1: "South",
    2: "South",
    3: "Southeast",
    4: "Southeast",
    5: "North",
    6: "North",
    7: "Northeast",
    8: "Northeast",
    9: "Central-West",
    10: "Central-West",
}

code = int(input("Enter the origin code: "))

print(f"Region: {REGIONS.get(code, 'invalid code')}")
