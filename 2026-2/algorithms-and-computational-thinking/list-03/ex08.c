// Question 8
// Write C code that declares a 3x3 matrix of integers. Ask the user to type the 9 values to fill
// the matrix. The main logic of the program must calculate and show on the screen only the sum of
// the numbers that make up the main diagonal of the matrix (Reminder: the main diagonal is formed
// by the elements where the row index is exactly equal to the column index).

#include <stdio.h>
#include <stdlib.h>

#define SIZE 3

int main(void) {
    int matrix[SIZE][SIZE];

    for (int i = 0; i < SIZE; i++) {
        for (int j = 0; j < SIZE; j++) {
            printf("Position [%d][%d]: ", i, j);
            if (scanf("%d", &matrix[i][j]) != 1) {
                fprintf(stderr, "Invalid input.\n");
                return EXIT_FAILURE;
            }
        }
    }

    int diagonal_sum = 0;
    for (int i = 0; i < SIZE; i++) {
        diagonal_sum += matrix[i][i];
    }

    printf("Main diagonal sum: %d\n", diagonal_sum);
    return EXIT_SUCCESS;
}
