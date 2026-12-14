// Question 5
// Write a program that reads the grades of a class of 20 students and stores them in an array.
// Calculate the class average and count how many students got a grade above the calculated
// average. Write the class average and the result of the count.

#include <stdio.h>
#include <stdlib.h>

#define STUDENT_COUNT 20

int main(void) {
    double grades[STUDENT_COUNT];
    double sum = 0;

    for (int i = 0; i < STUDENT_COUNT; i++) {
        printf("Student %d grade: ", i + 1);
        if (scanf("%lf", &grades[i]) != 1) {
            fprintf(stderr, "Invalid input.\n");
            return EXIT_FAILURE;
        }
        sum += grades[i];
    }

    double average = sum / STUDENT_COUNT;
    int above_average = 0;
    for (int i = 0; i < STUDENT_COUNT; i++) {
        if (grades[i] > average) {
            above_average++;
        }
    }

    printf("Class average: %.2f\n", average);
    printf("Students above average: %d\n", above_average);
    return EXIT_SUCCESS;
}
