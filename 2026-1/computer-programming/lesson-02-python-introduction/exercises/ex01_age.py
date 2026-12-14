# Page 42
# Write an algorithm that receives a person's birth year and the current year,
# then calculates and shows:
#   - The person's age;
#   - How old they will be in 2025;

REFERENCE_YEAR = 2025

birth_year = int(input("Enter the birth year: "))
current_year = int(input("Enter the current year: "))

print(f"Current age: {current_year - birth_year} years")
print(f"Age in {REFERENCE_YEAR}: {REFERENCE_YEAR - birth_year} years")
