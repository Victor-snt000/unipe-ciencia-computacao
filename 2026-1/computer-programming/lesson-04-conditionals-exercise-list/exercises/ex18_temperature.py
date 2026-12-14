# Page 3
# 18. Read a temperature and classify it:
#     - Cold (temperature < 15)
#     - Pleasant (between 15 and 30)
#     - Hot (temperature > 30)

temperature = float(input("Enter the temperature: "))

if temperature < 15:
    print("Cold")
elif temperature <= 30:
    print("Pleasant")
else:
    print("Hot")
