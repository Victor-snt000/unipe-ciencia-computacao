// Question 6
// Write C code that opens a text file called "salaries.txt" in read mode ("r"). (Attention:
// create this file manually in Notepad containing 5 numbers, one on each line, before testing the
// code). Use a loop together with the fscanf function to read the 5 salaries from the file.
// During the reading, the program must use logic to find out which is the highest salary read and,
// at the end, show it on the screen. Do not forget to close the file.

#include <stdio.h>
#include <stdlib.h>

#define FILE_NAME "salaries.txt"
#define SALARY_COUNT 5

int main(void) {
    FILE* file = fopen(FILE_NAME, "r");
    if (file == NULL) {
        perror(FILE_NAME);
        return EXIT_FAILURE;
    }

    double largest = 0;
    for (int i = 0; i < SALARY_COUNT; i++) {
        double salary;
        if (fscanf(file, "%lf", &salary) != 1) {
            fprintf(stderr, "The file %s must have %d valid numbers.\n", FILE_NAME,
                    SALARY_COUNT);
            fclose(file);
            return EXIT_FAILURE;
        }
        if (i == 0 || salary > largest) {
            largest = salary;
        }
    }
    fclose(file);

    printf("Highest salary: R$ %.2f\n", largest);
    return EXIT_SUCCESS;
}
