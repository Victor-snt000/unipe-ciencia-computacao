// Question 6
// Develop a program where the user enters their age and whether they have any chronic disease. If
// they have a chronic disease, they must also enter the number of diseases they have. The value of
// the health plan's monthly fee will receive a surcharge according to the table below, and at the
// end the program must report the total amount to be paid for the monthly fee.
//
//   Age               Base Rate      Add per Disease
//   0 – 18 years          83.15            0%
//   19 – 33 years        133.88            5%
//   33 – 44 years        203.73           10%
//   45 – 58 years        312.44           15%
//   Over 58 years        498.53           30%
//
// Notes on the interpretation: the "33 – 44" band in the table repeats the 33 of the previous band;
// here, 33 years old belongs to "19 – 33" and the next band goes from 34 to 44. The surcharge is
// applied per disease, that is, percentage × number of diseases, on the base rate.

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    double base_rate;
    double surcharge_per_disease;
} AgeBand;

static AgeBand age_band_for(int age) {
    if (age <= 18) {
        return (AgeBand){83.15, 0.00};
    }
    if (age <= 33) {
        return (AgeBand){133.88, 0.05};
    }
    if (age <= 44) {
        return (AgeBand){203.73, 0.10};
    }
    if (age <= 58) {
        return (AgeBand){312.44, 0.15};
    }
    return (AgeBand){498.53, 0.30};
}

int main(void) {
    int age;
    char answer;
    int diseases = 0;

    printf("Age: ");
    if (scanf("%d", &age) != 1 || age < 0) {
        fprintf(stderr, "Invalid age.\n");
        return EXIT_FAILURE;
    }

    printf("Do you have a chronic disease? (y/n): ");
    if (scanf(" %c", &answer) != 1 || (tolower(answer) != 'y' && tolower(answer) != 'n')) {
        fprintf(stderr, "Invalid answer.\n");
        return EXIT_FAILURE;
    }

    if (tolower(answer) == 'y') {
        printf("Number of chronic diseases: ");
        if (scanf("%d", &diseases) != 1 || diseases < 1) {
            fprintf(stderr, "Invalid quantity.\n");
            return EXIT_FAILURE;
        }
    }

    AgeBand band = age_band_for(age);
    double total = band.base_rate * (1 + band.surcharge_per_disease * diseases);

    printf("Total monthly fee: R$ %.2f\n", total);
    return EXIT_SUCCESS;
}
