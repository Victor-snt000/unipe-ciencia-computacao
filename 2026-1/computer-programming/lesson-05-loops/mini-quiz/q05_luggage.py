# Question 5
# A low-cost airline created a dynamic pricing system for checked luggage. The
# price charged depends on the weight of the bag and how far in advance the
# luggage was registered on the website (in days before the flight). The rules
# are:
#
#   FEE TABLE — LUGGAGE
#   - Weight up to 10 kg and registered 7 or more days in advance
#       → "Free luggage"
#   - Weight up to 10 kg and registered fewer than 7 days in advance
#       → "Fee of R$ 50.00"
#   - Weight between 10 kg and 23 kg (inclusive) → "Fee of R$ 120.00"
#   - Weight above 23 kg → "Fee of R$ 250.00 — excess luggage"
#
# Write a Python program with the variables weight (float) and days_in_advance
# (int). Correctly apply if, elif, else and the and operator to show the
# corresponding fee. Test with weight = 8.5 and days_in_advance = 10.
# Expected output: Free luggage

weight = 8.5
days_in_advance = 10

if weight <= 10 and days_in_advance >= 7:
    print("Free luggage")
elif weight <= 10:
    print("Fee of R$ 50.00")
elif weight <= 23:
    print("Fee of R$ 120.00")
else:
    print("Fee of R$ 250.00 — excess luggage")
