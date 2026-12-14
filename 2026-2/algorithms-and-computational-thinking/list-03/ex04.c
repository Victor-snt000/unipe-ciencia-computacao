// Question 4
// Write C code that defines a struct called "Product" containing "name" (string) and "price"
// (float). Create a function called "apply_discount" that receives a whole Product as a parameter,
// applies a 15% discount to its price and returns the updated struct. In main(), ask the user to
// fill in the product data, call the function to overwrite the original variable and print the
// new price with the discount applied.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NAME_SIZE 50
#define DISCOUNT 0.15f

typedef struct {
    char name[NAME_SIZE];
    float price;
} Product;

static Product apply_discount(Product product) {
    product.price *= 1 - DISCOUNT;
    return product;
}

int main(void) {
    Product product;

    printf("Product name: ");
    if (fgets(product.name, sizeof product.name, stdin) == NULL) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }
    product.name[strcspn(product.name, "\n")] = '\0';

    printf("Price: R$ ");
    if (scanf("%f", &product.price) != 1) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }

    product = apply_discount(product);

    printf("New price of %s with 15%% discount: R$ %.2f\n", product.name, product.price);
    return EXIT_SUCCESS;
}
