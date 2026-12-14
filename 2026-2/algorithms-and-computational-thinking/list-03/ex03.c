// Question 3
// Write a C program that asks the user to type a word (without spaces). Use a loop to go through
// the string character by character. Create a counter that is incremented only if the letter
// being analyzed is a vowel ('A', 'E', 'I', 'O', 'U', accepting uppercase and lowercase). At the
// end, show on the screen the total number of vowels found in the word.

#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

#define WORD_SIZE 50

int main(void) {
    char word[WORD_SIZE];
    int vowels = 0;

    printf("Enter a word: ");
    if (scanf("%49s", word) != 1) {
        fprintf(stderr, "Invalid input.\n");
        return EXIT_FAILURE;
    }

    for (int i = 0; word[i] != '\0'; i++) {
        switch (toupper((unsigned char)word[i])) {
            case 'A':
            case 'E':
            case 'I':
            case 'O':
            case 'U':
                vowels++;
                break;
            default:
                break;
        }
    }

    printf("Number of vowels: %d\n", vowels);
    return EXIT_SUCCESS;
}
