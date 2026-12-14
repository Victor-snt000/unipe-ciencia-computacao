# Question 3
# An electronics e-commerce site offers different types of warranty depending
# on the product's value and category. The after-sales system needs to
# automatically tell the customer which warranty applies to their purchase,
# according to the rules below:
#
#   WARRANTY RULES
#   - Product in the "premium" category and value above R$ 2,000
#       → "Extended warranty of 3 years"
#   - Product in the "premium" category and value up to R$ 2,000
#       → "Extended warranty of 2 years"
#   - Any other product → "Standard warranty of 1 year"
#
# Write a Python program with the variables category (string) and value
# (float). Use if, elif and the and operator to show the correct warranty. Test
# with category = "premium" and value = 2500.00.

category = "premium"
value = 2500.00

if category == "premium" and value > 2000:
    print("Extended warranty of 3 years")
elif category == "premium":
    print("Extended warranty of 2 years")
else:
    print("Standard warranty of 1 year")
