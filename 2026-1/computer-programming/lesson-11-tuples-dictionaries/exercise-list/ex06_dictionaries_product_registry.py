# Exercise list (.txt) — Exercise 6 (Dictionaries)
# Product Registry
# Write a program that reads the name and price of 4 products and stores each
# product as a dictionary inside a list, in the format:
# product = {'name': name, 'price': price}. After registering all the products,
# go through the list of dictionaries with for and show: all the products with
# name and price formatted in R$, the most expensive product (name and price),
# the cheapest product (name and price) and the average price with 2 decimal
# places. At the end, ask the user for a product name and say whether it is
# registered or not using the in operator while going through the list.
#
# Example output:
#   1. Rice - R$ 8.50
#   2. Beans - R$ 6.90
#   Most expensive: Oil - R$ 12.00
#   Cheapest: Salt - R$ 2.50
#   Average: R$ 7.48
#   'Rice' found in the registry.

from decimal import ROUND_HALF_UP, Decimal

COUNT = 4
CENTS = Decimal("0.01")

products = []
while len(products) < COUNT:
    name = input(f"Product {len(products) + 1} name: ").strip()
    price = Decimal(
        input("Price: R$ ")
    )  # Decimal avoids rounding errors with money
    products.append({"name": name, "price": price})

most_expensive = cheapest = products[0]
total = Decimal(0)
for position, product in enumerate(products, start=1):
    print(f"{position}. {product['name']} - R$ {product['price']:.2f}")
    total += product["price"]
    if product["price"] > most_expensive["price"]:
        most_expensive = product
    if product["price"] < cheapest["price"]:
        cheapest = product

print(f"Most expensive: {most_expensive['name']} - R$ {most_expensive['price']:.2f}")
print(f"Cheapest: {cheapest['name']} - R$ {cheapest['price']:.2f}")
average = (total / len(products)).quantize(CENTS, rounding=ROUND_HALF_UP)
print(f"Average: R$ {average}")

search = input("Enter a product name: ").strip()
if search in [product["name"] for product in products]:
    print(f"'{search}' found in the registry.")
else:
    print(f"'{search}' not found in the registry.")
