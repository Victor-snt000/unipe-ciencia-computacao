// Question 2
// Write a program to read 2 values and, if the second value entered is ZERO, a new value must be
// read, that is, the value zero cannot be accepted for the second value, and print the result of
// dividing the first value read by the second value read. (use the WHILE structure). Add an
// 'INVALID VALUE' message in case the second value entered is ZERO.

#include <stdio.h>
#include <stdlib.h>

static double read_value(const char* prompt) {
    double value;

    printf("%s", prompt);
    if (scanf("%lf", &value) != 1) {
        fprintf(stderr, "Invalid input.\n");
        exit(EXIT_FAILURE);
    }
    return value;
}

int main(void) {
    double first = read_value("First value: ");
    double second = read_value("Second value: ");

    while (second == 0) {
        printf("INVALID VALUE\n");
        second = read_value("Second value: ");
    }

    printf("%g / %g = %g\n", first, second, first / second);
    return EXIT_SUCCESS;
}
