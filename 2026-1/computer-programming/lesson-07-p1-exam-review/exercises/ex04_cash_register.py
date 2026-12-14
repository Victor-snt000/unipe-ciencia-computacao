# Page 3
# Exercise 04 — Cash Register
# Write a program that simulates a cash register. The program must loop reading
# product prices. For each product, ask whether the user wants to add more items
# (y/n).
#
#   - Accumulate the purchase total while the user answers "y".
#   - If the price typed is less than or equal to zero, show
#     "Invalid price! Enter it again." and do not add it to the total.
#   - When ending (answer "n"), show the purchase total.
#   - If the total is greater than R$ 200.00, apply a 10% discount and show the
#     amount with the discount.
#   - If the total is greater than R$ 500.00, apply a 15% discount.
#
# Example run:
#   Product price: 80.00
#   Add more? (y/n): y
#   Product price: 150.00
#   Add more? (y/n): n
#   Total: R$ 230.00
#   Discount of 10%: R$ 23.00
#   Total with discount: R$ 207.00

total = 0.0

answer = "y"
while answer == "y":
    price = float(input("Product price: "))
    if price <= 0:
        print("Invalid price! Enter it again.")
        continue

    total += price
    answer = input("Add more? (y/n): ").strip().lower()

print(f"Total: R$ {total:.2f}")

if total > 500:
    percentage = 15
elif total > 200:
    percentage = 10
else:
    percentage = 0

if percentage:
    discount = total * percentage / 100
    print(f"Discount of {percentage}%: R$ {discount:.2f}")
    print(f"Total with discount: R$ {total - discount:.2f}")
