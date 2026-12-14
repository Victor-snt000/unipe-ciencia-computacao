// Question 5
// Write a C program that declares a 3x3 matrix of integers. Ask the user to fill in all 9
// positions by typing only the number 0 (representing an empty space) or the number 1
// (representing a bomb in a minefield). After filling in the matrix, use nested loops to go
// through it, count how many bombs (number 1) there are in total and show the count on the screen.

#include <stdio.h>
#include <stdlib.h>

#define ROWS 3
#define COLUMNS 3

int main(void) {
    int field[ROWS][COLUMNS];

    for (int i = 0; i < ROWS; i++) {
        for (int j = 0; j < COLUMNS; j++) {
            do {
                printf("Position [%d][%d] (0 = empty, 1 = bomb): ", i, j);
                if (scanf("%d", &field[i][j]) != 1) {
                    fprintf(stderr, "Invalid input.\n");
                    return EXIT_FAILURE;
                }
            } while (field[i][j] != 0 && field[i][j] != 1);
        }
    }

    int bombs = 0;
    for (int i = 0; i < ROWS; i++) {
        for (int j = 0; j < COLUMNS; j++) {
            if (field[i][j] == 1) {
                bombs++;
            }
        }
    }

    printf("Total bombs: %d\n", bombs);
    return EXIT_SUCCESS;
}
