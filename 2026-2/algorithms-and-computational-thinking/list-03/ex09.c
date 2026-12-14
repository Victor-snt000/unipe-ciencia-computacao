// Question 9
// Write a C program that asks the user for a driver's name and the mileage covered by them during
// the day. Then, the program must open a text file called "daily_log.txt" in append mode ("a" -
// append) and write these two pieces of information on a new line. Run the program twice entering
// different data and check whether the file kept all the records without erasing the previous
// content.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define FILE_NAME "daily_log.txt"
#define NAME_SIZE 50

int main(void) {
    char driver[NAME_SIZE];
    double mileage;

    printf("Driver name: ");
    if (fgets(driver, sizeof driver, stdin) == NULL) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }
    driver[strcspn(driver, "\n")] = '\0';

    printf("Mileage covered: ");
    if (scanf("%lf", &mileage) != 1) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }

    FILE* file = fopen(FILE_NAME, "a");
    if (file == NULL) {
        perror(FILE_NAME);
        return EXIT_FAILURE;
    }
    fprintf(file, "Driver: %s | Mileage: %.1f km\n", driver, mileage);
    fclose(file);

    printf("Record added to %s\n", FILE_NAME);
    return EXIT_SUCCESS;
}
