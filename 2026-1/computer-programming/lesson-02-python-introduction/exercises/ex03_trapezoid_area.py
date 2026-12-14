# Page 44
# Write a program that receives the larger base, the smaller base, and the
# height of a trapezoid. It must calculate and show its area;

larger_base = float(input("Enter the larger base: "))
smaller_base = float(input("Enter the smaller base: "))
height = float(input("Enter the height: "))

area = (larger_base + smaller_base) * height / 2

print(f"Trapezoid area: {area:.2f}")
