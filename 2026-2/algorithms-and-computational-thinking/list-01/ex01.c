// Question 1
// Write a program to read a municipality's total number of voters and the number of blank, null
// and valid votes. Calculate and write the percentage that each one represents relative to the
// total number of voters.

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

static double percentage(int part, int total) {
    return 100.0 * part / total;
}

int main(void) {
    int total = read_integer("Total voters: ");
    int blank = read_integer("Blank votes: ");
    int null_votes = read_integer("Null votes: ");
    int valid = read_integer("Valid votes: ");

    if (total <= 0 || blank < 0 || null_votes < 0 || valid < 0 ||
        blank + null_votes + valid > total) {
        fprintf(stderr, "Values inconsistent with the total number of voters.\n");
        return EXIT_FAILURE;
    }

    printf("Blank: %.2f%%\n", percentage(blank, total));
    printf("Null: %.2f%%\n", percentage(null_votes, total));
    printf("Valid: %.2f%%\n", percentage(valid, total));
    return EXIT_SUCCESS;
}
