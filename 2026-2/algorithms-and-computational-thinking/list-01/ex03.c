// Question 3
// Write a program to calculate and write the value of S:
//
//   S = 1 + 3/2 + 5/3 + 7/4 + ... + 99/50
//
// (the i-th term is (2i - 1) / i, for i from 1 to 50)

#include <stdio.h>

int main(void) {
    double sum = 0;

    for (int i = 1; i <= 50; i++) {
        sum += (2.0 * i - 1) / i;
    }

    printf("S = %.6f\n", sum);
    return 0;
}
