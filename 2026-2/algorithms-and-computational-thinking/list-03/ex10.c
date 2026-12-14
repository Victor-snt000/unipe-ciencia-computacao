// Question 10
// Write C code that integrates the contents studied. First, define a struct called "Cargo" with
// the attributes "weight_kg" (float) and "freight_cost" (float). Create a function called
// "calculate_freight" that receives a Cargo struct, calculates the freight by charging R$ 5.00
// per kilo, updates the freight_cost attribute and returns the updated struct. In main(), create
// an array with 3 Cargos and ask the user for the weights. Use a loop to pass each cargo through
// the function. Finally, open a file called "cargo_report.txt" in write mode ("w") and write the
// weight and the freight cost of the 3 cargos.

#include <stdio.h>
#include <stdlib.h>

#define FILE_NAME "cargo_report.txt"
#define CARGO_COUNT 3
#define PRICE_PER_KILO 5.00f

typedef struct {
    float weight_kg;
    float freight_cost;
} Cargo;

static Cargo calculate_freight(Cargo cargo) {
    cargo.freight_cost = cargo.weight_kg * PRICE_PER_KILO;
    return cargo;
}

int main(void) {
    Cargo cargos[CARGO_COUNT];

    for (int i = 0; i < CARGO_COUNT; i++) {
        printf("Cargo %d weight (kg): ", i + 1);
        if (scanf("%f", &cargos[i].weight_kg) != 1 || cargos[i].weight_kg < 0) {
            fprintf(stderr, "Invalid weight.\n");
            return EXIT_FAILURE;
        }
        cargos[i] = calculate_freight(cargos[i]);
    }

    FILE* file = fopen(FILE_NAME, "w");
    if (file == NULL) {
        perror(FILE_NAME);
        return EXIT_FAILURE;
    }
    for (int i = 0; i < CARGO_COUNT; i++) {
        fprintf(file, "Cargo %d: weight = %.2f kg | freight = R$ %.2f\n", i + 1,
                cargos[i].weight_kg, cargos[i].freight_cost);
    }
    fclose(file);

    printf("Report saved to %s\n", FILE_NAME);
    return EXIT_SUCCESS;
}
