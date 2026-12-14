// Question 10
// Write a program that receives a string from the user. The program prints the string without its
// vowels.

#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TEXT_SIZE 1024

static bool is_vowel(char letter) {
    return letter != '\0' && strchr("aeiou", tolower((unsigned char)letter)) != NULL;
}

int main(void) {
    char text[TEXT_SIZE];

    printf("Enter a string: ");
    if (fgets(text, sizeof text, stdin) == NULL) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }
    text[strcspn(text, "\n")] = '\0';

    printf("Without vowels: ");
    for (const char* letter = text; *letter != '\0'; letter++) {
        if (!is_vowel(*letter)) {
            putchar(*letter);
        }
    }
    putchar('\n');
    return EXIT_SUCCESS;
}
