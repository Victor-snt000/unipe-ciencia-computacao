# Page 15
# Write a program that repeats the following tasks, until the code 0 is typed:
#   - Read the product code;
#   - Read the quantity purchased;
#   - If the code is 1, write 'Notebook – R$ 12.00'; if it is 2, write
#     'Ruler – R$ 2.50'; if it is 3, write 'Eraser – R$ 0.25'; if it is 4,
#     write 'Backpack – R$ 50.00';
#   - Calculate and show the total to be paid (price * quantity);

PRODUCTS = {
    1: ("Notebook", 12.00),
    2: ("Ruler", 2.50),
    3: ("Eraser", 0.25),
    4: ("Backpack", 50.00),
}

code = int(input("Product code (0 to exit): "))
while code != 0:
    quantity = int(input("Quantity purchased: "))

    if code in PRODUCTS:
        name, price = PRODUCTS[code]
        print(f"{name} – R$ {price:.2f}")
        print(f"Total to pay: R$ {price * quantity:.2f}")
    else:
        print("Invalid product code")

    code = int(input("Product code (0 to exit): "))
