// Question 9
// Write a program with a function that reads a message from the keyboard and prints how many
// letters A, E, I, O, U this message has. Consider lowercase and uppercase.

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MESSAGE_SIZE 1024

static bool is_vowel(char letter) {
    return letter != '\0' && strchr("aeiou", tolower((unsigned char)letter)) != NULL;
}

// Reads a message from the keyboard and returns how many vowels (A, E, I, O, U) it has.
static int read_and_count_vowels(void) {
    char message[MESSAGE_SIZE];
    int vowels = 0;

    printf("Enter a message: ");
    if (fgets(message, sizeof message, stdin) == NULL) {
        fprintf(stderr, "Invalid input.\n");
        exit(EXIT_FAILURE);
    }

    for (const char* letter = message; *letter != '\0'; letter++) {
        if (is_vowel(*letter)) {
            vowels++;
        }
    }
    return vowels;
}

int main(void) {
    printf("Number of vowels: %d\n", read_and_count_vowels());
    return EXIT_SUCCESS;
}
