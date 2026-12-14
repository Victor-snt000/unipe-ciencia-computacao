# Page 1
# Exercise 01 — Temperature Classifier
# Write a program that reads the current temperature in degrees Celsius and
# classifies the weather according to the rules below. At the end, show the
# classification found.
#
#   - Temperature below 10°C → show "Freezing cold. Bundle up!"
#   - Between 10°C and 19°C (inclusive) → show "Cold weather. Wear a coat."
#   - Between 20°C and 29°C (inclusive) → show "Pleasant weather. Enjoy the day!"
#   - Between 30°C and 39°C (inclusive) → show "Moderate heat. Stay hydrated."
#   - 40°C or above → show "Extreme heat. Avoid sun exposure!"
#
# Example — Input: 35 | Expected output: Moderate heat. Stay hydrated.

temperature = float(input("Current temperature (°C): "))

if temperature < 10:
    print("Freezing cold. Bundle up!")
elif temperature < 20:
    print("Cold weather. Wear a coat.")
elif temperature < 30:
    print("Pleasant weather. Enjoy the day!")
elif temperature < 40:
    print("Moderate heat. Stay hydrated.")
else:
    print("Extreme heat. Avoid sun exposure!")
