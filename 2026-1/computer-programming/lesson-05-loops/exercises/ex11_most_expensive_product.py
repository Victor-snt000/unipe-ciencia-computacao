# Page 29
# Write a program that receives the price of 10 products and shows the price of
# the most expensive product;

prices = [float(input(f"Price of product {i}: R$ ")) for i in range(1, 11)]

print(f"Most expensive product: R$ {max(prices):.2f}")
