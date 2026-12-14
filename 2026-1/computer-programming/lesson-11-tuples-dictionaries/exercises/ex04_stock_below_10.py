# Page 14 (slides) — Exercise 3
# Create a dictionary with the stock of 4 products. Go through the dictionary and
# show the products with stock below 10 units with the message 'Restock!'.

MIN_STOCK = 10

stock = {"Rice": 5, "Beans": 30, "Oil": 8, "Sugar": 25}

for product, quantity in stock.items():
    if quantity < MIN_STOCK:
        print(f"{product}: {quantity} units - Restock!")
