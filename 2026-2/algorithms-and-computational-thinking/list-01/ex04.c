// Question 4
// Write a program that reads the names of 10 people and stores the names read in an array. After
// that, the algorithm must read 1 more person's name and then write the message FOUND, if the name
// is among the 10 names read previously (stored in the array), or NOT FOUND otherwise.

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NAME_COUNT 10
#define NAME_SIZE 50

static void read_name(const char* prompt, char* destination, int size) {
    printf("%s", prompt);
    if (fgets(destination, size, stdin) == NULL) {
        fprintf(stderr, "Invalid input.\n");
        exit(EXIT_FAILURE);
    }
    destination[strcspn(destination, "\n")] = '\0';
}

int main(void) {
    char names[NAME_COUNT][NAME_SIZE];
    char searched[NAME_SIZE];
    char prompt[NAME_SIZE];

    for (int i = 0; i < NAME_COUNT; i++) {
        snprintf(prompt, sizeof prompt, "Name %d: ", i + 1);
        read_name(prompt, names[i], NAME_SIZE);
    }

    read_name("Name to search for: ", searched, NAME_SIZE);

    int found = 0;
    for (int i = 0; i < NAME_COUNT && !found; i++) {
        found = strcmp(names[i], searched) == 0;
    }

    printf("%s\n", found ? "FOUND" : "NOT FOUND");
    return EXIT_SUCCESS;
}
