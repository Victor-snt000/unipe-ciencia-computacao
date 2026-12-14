// Question 7
// Write a program to read a value A and a value N. Print the sum of the N numbers starting from A
// (inclusive). If N is negative or zero, a new number must be read for N (only for N).
//
// Test values:
//   A = 3;  N = 2; Sum = 7 (3+4)
//   A = 4;  N = 5; Sum = 30 (4+5+6+7+8)
//   A = -2; N = 4; Sum = -2 (-2+ -1 + 0 + 1)

#include <stdio.h>
#include <stdlib.h>

static int read_integer(const char* prompt) {
    int value;

    printf("%s", prompt);
    if (scanf("%d", &value) != 1) {
        fprintf(stderr, "Invalid input.\n");
        exit(EXIT_FAILURE);
    }
    return value;
}

int main(void) {
    int a = read_integer("Value of A: ");
    int n = read_integer("Value of N: ");

    while (n <= 0) {
        printf("N must be positive.\n");
        n = read_integer("Value of N: ");
    }

    long sum = 0;
    for (int i = 0; i < n; i++) {
        sum += a + i;
    }

    printf("Sum = %ld\n", sum);
    return EXIT_SUCCESS;
}
