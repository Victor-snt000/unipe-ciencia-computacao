# Page 1
# 4. Read three numbers and say which one is the largest.

numbers = [float(input(f"Enter number {i}: ")) for i in range(1, 4)]

print(f"The largest is {max(numbers)}")
