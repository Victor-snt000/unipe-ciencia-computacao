# Page 2
# 9. Read the amount of a purchase.
#    If the amount is greater than 100, apply a 10% discount and show the final amount.

DISCOUNT = 0.10

amount = float(input("Enter the purchase amount: R$ "))

if amount > 100:
    amount *= 1 - DISCOUNT

print(f"Final amount: R$ {amount:.2f}")
