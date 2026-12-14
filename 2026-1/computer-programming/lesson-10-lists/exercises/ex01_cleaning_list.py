# Page 10 (slides)
# Exercise
# 1. Create a list containing the following elements: Detergent, Disinfectant,
#    Bleach, Washing powder, Gloves, Paper towel.
# 2. Print the list
# 3. Change the first element of the list to Bar soap
# 4. Print the size of the list
# 5. Print the last element of the list
# 6. Delete the Disinfectant
# 7. Create a second list containing: Sponge, Broom, Duster
# 8. Concatenate this list to the first one

# 1 and 2
products = [
    "Detergent",
    "Disinfectant",
    "Bleach",
    "Washing powder",
    "Gloves",
    "Paper towel",
]
print(products)

# 3
products[0] = "Bar soap"

# 4
print(f"List size: {len(products)}")

# 5
print(f"Last element: {products[-1]}")

# 6
products.remove("Disinfectant")

# 7
utensils = ["Sponge", "Broom", "Duster"]

# 8
products += utensils
print(products)
