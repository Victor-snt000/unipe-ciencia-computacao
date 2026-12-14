// Question 8
// Write a program to read an array of 20 positive integers. Print the number and which prime
// numbers are present in it.

#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

#define SIZE 20

static bool is_prime(int number) {
    if (number < 2) {
        return false;
    }
    for (int divisor = 2; divisor * divisor <= number; divisor++) {
        if (number % divisor == 0) {
            return false;
        }
    }
    return true;
}

int main(void) {
    int numbers[SIZE];

    for (int i = 0; i < SIZE; i++) {
        do {
            printf("Position %d (positive integer): ", i + 1);
            if (scanf("%d", &numbers[i]) != 1) {
                fprintf(stderr, "Invalid input.\n");
                return EXIT_FAILURE;
            }
        } while (numbers[i] <= 0);
    }

    int count = 0;
    printf("Primes found:");
    for (int i = 0; i < SIZE; i++) {
        if (is_prime(numbers[i])) {
            printf(" %d", numbers[i]);
            count++;
        }
    }
    printf("\nNumber of primes: %d\n", count);
    return EXIT_SUCCESS;
}
