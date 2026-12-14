# Exercise list (.txt) — Exercise 3 (Python Lists)
# Product Stock
# Write a program that reads the name and the quantity in stock of 5 products,
# storing the names in one list and the quantities in another parallel list.
# After reading, show: all products with stock below 10 units with the message
# "Restock!", all products with stock between 10 and 50 units with the message
# "Regular stock.", and all products with stock above 50 units with the message
# "Stock OK.". At the end, show the name of the product with the largest
# quantity in stock.
#
# Example output:
#   Rice - 5 units: Restock!
#   Beans - 30 units: Regular stock.
#   Oil - 80 units: Stock OK.
#   Product with the most stock: Oil.

COUNT = 5

products = []
stocks = []
while len(products) < COUNT:
    products.append(input(f"Product {len(products) + 1} name: ").strip())
    stocks.append(int(input("Quantity in stock: ")))

for product, stock in zip(products, stocks, strict=True):
    if stock < 10:
        status = "Restock!"
    elif stock <= 50:
        status = "Regular stock."
    else:
        status = "Stock OK."
    print(f"{product} - {stock} units: {status}")

print(f"Product with the most stock: {products[stocks.index(max(stocks))]}.")
