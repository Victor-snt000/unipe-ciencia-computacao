// Question 1
// Write a C program that asks the user for an integer. Use a loop (for or while) to calculate the
// multiplication table of that number (from 1 to 10). Instead of showing the result on the screen,
// the program must create a text file called "multiplication_table.txt" in write mode ("w") and
// write the whole table to it, writing one equation per line (Example: 5 x 1 = 5).

#include <stdio.h>
#include <stdlib.h>

#define FILE_NAME "multiplication_table.txt"

int main(void) {
    int number;

    printf("Enter an integer: ");
    if (scanf("%d", &number) != 1) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }

    FILE* file = fopen(FILE_NAME, "w");
    if (file == NULL) {
        perror(FILE_NAME);
        return EXIT_FAILURE;
    }

    for (int multiplier = 1; multiplier <= 10; multiplier++) {
        fprintf(file, "%d x %d = %d\n", number, multiplier, number * multiplier);
    }
    fclose(file);

    printf("Multiplication table saved to %s\n", FILE_NAME);
    return EXIT_SUCCESS;
}
