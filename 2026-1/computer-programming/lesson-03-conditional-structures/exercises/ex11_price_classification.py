# Page 36
# Write a program that receives a product's price and, according to the tables
# below, calculates and shows the new price and the classification;
#
#   TABLE 1 – RAISE PERCENTAGE
#   Up to R$ 50.00                  5%
#   Between R$ 50.00 and R$ 100.00  10%
#   Above R$ 100.00                 15%
#
#   TABLE 2 – CLASSIFICATIONS
#   NEW PRICE                                  CLASSIFICATION
#   Up to R$ 80.00                             Cheap
#   Between R$ 80.00 and R$ 120.00 (inclusive)   Normal
#   Between R$ 120.00 and R$ 200.00 (inclusive)  Expensive
#   Greater than R$ 200.00                     Very expensive

price = float(input("Enter the product's price: R$ "))

if price <= 50:
    percentage = 0.05
elif price <= 100:
    percentage = 0.10
else:
    percentage = 0.15

new_price = price * (1 + percentage)

if new_price <= 80:
    classification = "Cheap"
elif new_price <= 120:
    classification = "Normal"
elif new_price <= 200:
    classification = "Expensive"
else:
    classification = "Very expensive"

print(f"New price: R$ {new_price:.2f} - {classification}")
