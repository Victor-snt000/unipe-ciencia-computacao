// Question 2
// Write C code that creates an array of decimal numbers (float) with 5 positions to store the race
// times of 5 athletes. Ask the user to type the 5 times. Then, create logic with loops to sort
// this array from the shortest time to the longest time (Hint: use the bubble sort method).
// Finally, show the sorted podium on the screen. All the logic must be done inside the main
// function.

#include <stdio.h>
#include <stdlib.h>

#define ATHLETE_COUNT 5
#define PODIUM_SPOTS 3

int main(void) {
    float times[ATHLETE_COUNT];

    for (int i = 0; i < ATHLETE_COUNT; i++) {
        printf("Athlete %d time: ", i + 1);
        if (scanf("%f", &times[i]) != 1) {
            fprintf(stderr, "Invalid input.\n");
            return EXIT_FAILURE;
        }
    }

    // Bubble Sort: on each pass, the largest remaining time "floats" to the end of the array
    for (int pass = 0; pass < ATHLETE_COUNT - 1; pass++) {
        for (int i = 0; i < ATHLETE_COUNT - 1 - pass; i++) {
            if (times[i] > times[i + 1]) {
                float temp = times[i];
                times[i] = times[i + 1];
                times[i + 1] = temp;
            }
        }
    }

    printf("\nPodium:\n");
    for (int i = 0; i < ATHLETE_COUNT; i++) {
        if (i == PODIUM_SPOTS) {
            printf("Other finishers:\n");
        }
        printf("Place %d: %.2f\n", i + 1, times[i]);
    }
    return EXIT_SUCCESS;
}
