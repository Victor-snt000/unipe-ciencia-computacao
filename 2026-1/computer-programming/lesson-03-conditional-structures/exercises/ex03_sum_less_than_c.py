# Page 15
# Write a program that reads three integer values A, B and C and says whether
# the sum A + B is less than C;

a = int(input("Enter the value of A: "))
b = int(input("Enter the value of B: "))
c = int(input("Enter the value of C: "))

if a + b < c:
    print(f"A + B ({a + b}) is less than C ({c})")
else:
    print(f"A + B ({a + b}) is not less than C ({c})")
